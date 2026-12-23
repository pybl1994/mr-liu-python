# -*- coding: utf-8 -*-
"""由笔记本（.ipynb）生成讲义：handouts/<名>_讲义.md 与同名 PDF。

用法：python make_pdfs.py
- 讲义 md：markdown 格原样保留，代码格转成代码围栏，与笔记本内容一致。
- 讲义 PDF：用 matplotlib 排版渲染（A4）。需要 matplotlib；若系统只有
  Noto Sans CJK 的 TTC 字体，会借助 fonttools 自动拆出简体中文字面
  （pip install fonttools）。缺工具时只生成 md 并给出提示。

老师维护用脚本：改完任何 .ipynb 后运行一次，讲义即同步更新。
"""
import glob
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "handouts")
os.makedirs(OUTDIR, exist_ok=True)

TTC_REGULAR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
TTC_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def notebook_to_markdown(nb):
    parts = []
    for cell in nb["cells"]:
        src = cell["source"]
        if isinstance(src, list):
            src = "".join(src)
        if cell["cell_type"] == "markdown":
            parts.append(src.rstrip())
        elif cell["cell_type"] == "code":
            parts.append("```python\n" + src.rstrip() + "\n```")
    return "\n\n".join(parts) + "\n"


# ---------------------------------------------------------------- 字体
def get_cjk_fonts():
    """返回 (regular_path, bold_path)；优先拆 TTC 的简体字面，否则退回 TTC 本身。"""
    cache = os.path.join(tempfile.gettempdir(), "noto_sc_fonts")
    reg_out = os.path.join(cache, "NotoSansSC-Regular.otf")
    bold_out = os.path.join(cache, "NotoSansSC-Bold.otf")
    if os.path.exists(reg_out) and os.path.exists(bold_out):
        return reg_out, bold_out
    if os.path.exists(TTC_REGULAR):
        try:
            from fontTools.ttLib import TTCollection
            os.makedirs(cache, exist_ok=True)
            ok = True
            for src, out in ((TTC_REGULAR, reg_out), (TTC_BOLD, bold_out)):
                if not os.path.exists(src):
                    ok = False
                    break
                coll = TTCollection(src)
                saved = False
                for f in coll.fonts:
                    name = f["name"].getDebugName(1) or ""
                    if "SC" in name and "Mono" not in name:
                        f.save(out)
                        saved = True
                        break
                ok = ok and saved
            if ok:
                return reg_out, bold_out
        except Exception:
            pass
        # 退回：直接用 TTC（matplotlib 取第一个字面，个别字形为日式变体）
        return TTC_REGULAR, TTC_BOLD if os.path.exists(TTC_BOLD) else TTC_REGULAR
    return None, None


# ---------------------------------------------------------------- 排版
PAGE_W, PAGE_H = 595.27, 841.89          # A4, pt
MARGIN = 54.0
CONTENT_W = PAGE_W - 2 * MARGIN
TOP_Y = PAGE_H - MARGIN
BOTTOM_Y = MARGIN


def parse_blocks(md_text):
    """把 markdown 拆成 (kind, text) 块：h1/h2/h3/body/code/table。"""
    blocks = []
    in_code = False
    code_buf = []
    para = []

    def flush_para():
        if para:
            blocks.append(("body", " ".join(para)))
            para.clear()

    for raw in md_text.split("\n"):
        line = raw.rstrip()
        if line.strip().startswith("```"):
            if in_code:
                blocks.append(("code", "\n".join(code_buf)))
                code_buf = []
            else:
                flush_para()
            in_code = not in_code
            continue
        if in_code:
            code_buf.append(line)
            continue
        s = line.strip()
        if not s:
            flush_para()
            continue
        if s.startswith("### "):
            flush_para(); blocks.append(("h3", s[4:]))
        elif s.startswith("## "):
            flush_para(); blocks.append(("h2", s[3:]))
        elif s.startswith("# "):
            flush_para(); blocks.append(("h1", s[2:]))
        elif s.startswith("|"):
            flush_para()
            if set(s) <= set("|-: "):
                continue
            blocks.append(("table", s))
        elif s.startswith("> "):
            flush_para(); blocks.append(("body", s[2:]))
        else:
            para.append(s)
    flush_para()
    if code_buf:
        blocks.append(("code", "\n".join(code_buf)))
    return blocks


EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\u2300-\u23FF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u2705\u2714\u2716]")

def clean_inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = text.replace("`", "")
    text = EMOJI_RE.sub("", text)   # 讲义字体无 emoji 字形，PDF 里去掉（笔记本中保留）
    return text.strip()


def build_pdf(md_text, pdf_path, fonts):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    from matplotlib.font_manager import FontProperties
    from matplotlib.ft2font import FT2Font
    from matplotlib.patches import Rectangle

    reg_path, bold_path = fonts
    fp_reg = FontProperties(fname=reg_path)
    fp_bold = FontProperties(fname=bold_path)
    measurer = FT2Font(reg_path)

    def text_width(s, size):
        measurer.set_size(size, 72)
        measurer.set_text(s)
        return measurer.get_width_height()[0] / 64.0   # 返回值是 26.6 定点数

    def wrap(s, size, max_w):
        lines, cur, last_space = [], "", -1
        for ch in s:
            if ch == " ":
                last_space = len(cur)
            trial = cur + ch
            if text_width(trial, size) > max_w and cur:
                if last_space > 0 and len(cur) - last_space < 18:
                    lines.append(cur[:last_space])
                    cur = cur[last_space + 1:] + ch
                else:
                    lines.append(cur)
                    cur = ch
                last_space = -1
            else:
                cur = trial
        if cur:
            lines.append(cur)
        return lines

    STYLES = {  # kind: (size, bold, space_before, line_ratio)
        "h1": (16.0, True, 10, 1.45),
        "h2": (13.0, True, 9, 1.45),
        "h3": (11.5, True, 7, 1.45),
        "body": (10.3, False, 3, 1.6),
        "table": (8.4, False, 1, 1.5),
        "code": (8.6, False, 2, 1.5),
    }

    pages = []          # 每页是绘制指令列表
    ops = []
    y = TOP_Y

    def new_page():
        nonlocal ops, y
        if ops:
            pages.append(ops)
        ops = []
        y = TOP_Y

    def emit_line(text, size, bold, is_code=False):
        nonlocal y
        lh = size * 1.5 if is_code else size * 1.6
        if y - lh < BOTTOM_Y:
            new_page()
        ops.append(("text", MARGIN, y - size, text, size, bold))
        y -= lh

    for kind, text in parse_blocks(md_text):
        size, bold, space_before, _ = STYLES[kind]
        y -= space_before
        if y < BOTTOM_Y + 30:
            new_page()
        text = clean_inline(text)
        if kind == "code":
            code_lines = text.split("\n")
            block_h = sum(size * 1.5 for _ in code_lines) + 6
            if y - block_h < BOTTOM_Y and block_h < (TOP_Y - BOTTOM_Y):
                new_page()
            top = y
            for ln in code_lines:
                emit_line(ln if ln else " ", size, False, is_code=True)
            ops.append(("rect", MARGIN - 6, y - 2, CONTENT_W + 12, top - y + size + 4))
        elif kind == "table":
            emit_line(text, size, False, is_code=True)
        else:
            for ln in wrap(text, size, CONTENT_W):
                emit_line(ln, size, bold)
    if ops:
        pages.append(ops)

    total = len(pages)
    with PdfPages(pdf_path) as pdf:
        for i, page_ops in enumerate(pages, 1):
            fig = plt.figure(figsize=(PAGE_W / 72, PAGE_H / 72))
            ax = fig.add_axes([0, 0, 1, 1])
            ax.set_xlim(0, PAGE_W)
            ax.set_ylim(0, PAGE_H)
            ax.axis("off")
            for op in page_ops:
                if op[0] == "rect":
                    _, x, yy, w, h = op
                    ax.add_patch(Rectangle((x, yy), w, h, facecolor="#F2F2F2",
                                           edgecolor="none", zorder=0))
            for op in page_ops:
                if op[0] == "text":
                    _, x, yy, text, size, bold = op
                    ax.text(x, yy, text, fontproperties=fp_bold if bold else fp_reg,
                            fontsize=size, va="baseline", zorder=2)
            ax.text(PAGE_W / 2, 28, f"- {i} / {total} -", ha="center",
                    fontproperties=fp_reg, fontsize=8, color="#888888")
            pdf.savefig(fig)
            plt.close(fig)
    return total


def main():
    notebooks = sorted(glob.glob(os.path.join(HERE, "module*.ipynb")))
    if not notebooks:
        print("没有找到 module*.ipynb")
        return
    fonts = get_cjk_fonts()
    have_pdf = fonts[0] is not None
    if not have_pdf:
        print("提示：未找到可用的中文字体，只生成讲义 md。")
    for path in notebooks:
        stem = os.path.splitext(os.path.basename(path))[0]
        with open(path, encoding="utf-8") as f:
            nb = json.load(f)
        md_text = notebook_to_markdown(nb)
        md_path = os.path.join(OUTDIR, stem + "_讲义.md")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(md_text)
        print("讲义 md:", os.path.basename(md_path))
        if have_pdf:
            pdf_path = os.path.join(OUTDIR, stem + "_讲义.pdf")
            try:
                n = build_pdf(md_text, pdf_path, fonts)
                print(f"讲义 PDF: {os.path.basename(pdf_path)}（{n} 页）")
            except Exception as e:
                print("PDF 生成失败（", stem, "）：", type(e).__name__, e)


if __name__ == "__main__":
    sys.exit(main())
