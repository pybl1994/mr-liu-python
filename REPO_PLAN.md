# 独立仓库方案（REPO_PLAN）

> 状态：**已执行完毕（2026-12-23）——教程本体已推入 `pybl1994/mr-liu-python`（提交 `08e6b2ef`，40 个文件，blob SHA 抽查一致）；站点课程页已改链指向新仓并删掉站内 17 个重文件（仅保留全集在线版）；只剩 Release v7 与仓库 Description/Website/Topics 三件网页端粘贴操作待 Binghan 本人完成，文案见 `RELEASE_NOTES.md`。详见 ITERATION_LOG v7.4 补记。**
> 日期：2026-12-23。背景：教程从网站仓库（pybl1994.github.io）拆出，建独立公开 repo；本站只留课程展示页 + 链接。
> 拆分理由（已核实）：① 讲义 PDF 可正常进仓库/Release，不再受快照推送"只收文本"限制；② 独立版本号、Release 打包下载、学生可 clone/fork、issues 收反馈；③ 网站仓库保持干净（教程目前占站点 3.24 MB / 18 个文件）；④ 以他名字命名的教程 repo 本身是个人 IP 资产。
> 注意：拆 repo **不治 .io 卡顿**——全集页慢是因为单个文件 685 KB，与放在哪个仓库无关；提速要靠全集页按模块拆页，可与迁移一并做。

---

## 一、仓库名候选（已逐一核查）

核查方法（2026-12-23）：`github.com/pybl1994/<候选名>` 全部返回 **404（用户名下可用）**；再查 GitHub/网页搜索有无同名知名仓库会把我们埋掉。

| 候选名 | pybl1994 下可用 | 搜索碰撞 | 一句话理由 |
|---|---|---|---|
| **mr-liu-python** ✅ 推荐 | 可用（404） | 无同名仓库命中 | 短、好念、好拼：中国学生听写零障碍（mr + 刘的拼音 + python）；带个人 IP；且可成系列——以后 mr-liu-java、mr-liu-physics 同格式扩展 |
| python-for-curious-minds | 可用（404） | 无同名仓库命中 | 接他的品牌语 "A little world for curious minds"，气质最对、搜索独占性强；缺点是长（24 字符），"curious" 对零基础学生拼写不友好，口头报网址容易出错 |
| python-from-zero | 可用（404） | **碰撞重**：已有 nuel-logics/python-from-zero 课程、pythonfromzero.io、devfoxlabs 等多个同名课程品牌在用这个短语 | 与课程英文名「Python from Zero」字面一致，但这个短语已被多家占用，搜 "python from zero" 永远排不到前面，品牌等于给别人做嫁衣 |
| learn-python-by-doing | 可用（404） | 无同名仓库；但 "learn python" 赛道被 trekhleb/learn-python（约 1.9 万星）等大仓占据 | 准确传达"边学边做"，但太通用、没有任何个人标识，记不住是谁的课 |

**推荐：`pybl1994/mr-liu-python`**
理由汇总：个人 IP 路线下，仓库名就是品牌资产——带署名、短、学生拼不错、还能长成一个系列。课程名「零基础 Python：边学边做 / Python from Zero」放在仓库标题和 README 大标题里，不必塞进 URL。

---

## 二、许可证方案

本仓库是"代码 + 讲解文字混排"的内容型仓库（.ipynb 里代码格和文字格交替，另有讲义 PDF/HTML）。四个选项的实际效果：

| | 学生自用 | 其他老师复用 | 机构打包转售 | 改编后做衍生课 | 说明 |
|---|---|---|---|---|---|
| **MIT**（马哥用的） | ✅ | ✅ 含商用 | ⚠️ **允许**，署名即可拿去卖 | ✅ 含闭源商用 | 传播最大化，但挡不住培训机构把整套课打包收费——与他"版权红线 + 非商业定位"冲突 |
| **CC BY-NC-SA 4.0** | ✅ | ✅ 限非商业、须署名、衍生须同证开源 | 🚫 **禁止**（NC 非商业条款） | ✅ 限非商业 + 同证 | 署名 + 非商业 + 相同方式共享。专为内容设计，对代码是"能用但不理想"（CC 官方不建议用于软件；学生把示例代码抄进自己的商业/科研项目会沾 NC 限制，是个小别扭） |
| CC BY-SA 4.0 | ✅ | ✅ 含商用 | ⚠️ 允许商用（须同证开源） | ✅ 含商用 | 只比 MIT 多了"衍生必须开源"，挡不住商用转售，不符合定位，排除 |
| **双证：文字 CC BY-NC-SA 4.0 + 代码 MIT** ✅ 推荐 | ✅ | ✅ | 🚫 讲解/讲义禁止商用转售 | 讲解限非商业同证；代码随便用 | 各管一摊：课的内容卖不了，代码不设限——学生把示例代码用进自己的项目（哪怕将来商用、发论文）都不受牵连 |

**推荐：双证（Dual Licence）**
- 讲解文字、讲义、速查表、图 → **CC BY-NC-SA 4.0**
- 示例代码、练习代码、工具脚本（如 make_pdfs.py）→ **MIT**

理由：他的三条既定立场正好被双证同时满足——非营利公益定位 + 版权红线（NC+SA 挡住机构打包转售和改头换面），同时希望学生和老师自由使用（代码 MIT 不给学生的后续使用留任何尾巴；老师非商业复用讲解只需署名 + 同证共享）。马哥用纯 MIT 是他的选择（他靠视频和私教变现，文字送出去无所谓）；Binghan 的模式不同，照抄 MIT 等于把唯一的护城河送掉。

GitHub 操作提示：
- GitHub 建仓时的 licence 选择器里没有"双证"选项，也没有 CC BY-NC-SA（选择器只有常见开源证 + CC0）。**不要在建仓时选证**，建空仓后手动放许可证文件，GitHub 的许可证识别（Licensee）能识别 CC BY-NC-SA 4.0 并在仓库页显示。
- 文件放法（业界通行做法，如微软课程仓）：仓库根放 `LICENSE`（CC BY-NC-SA 4.0 全文，管内容）+ `LICENSE-CODE`（MIT 全文，管代码），README 许可证一节写清哪部分归哪证。仓库侧栏可能显示为 "CC BY-NC-SA 4.0" 或 Other，均正常。
- 若他嫌双证麻烦，单证备选就是 **CC BY-NC-SA 4.0 一证到底**（代码的小别扭对零基础教学场景影响很小）；**不建议纯 MIT**。

### README 许可证一节（草案，建仓时直接用）

> ## 许可证
> 本教程采用双许可证：讲解文字、讲义与速查表采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh)（署名—非商业性使用—相同方式共享）——老师和学生可自由使用、改编和分享，但不得用于商业目的，改编版须以相同许可证发布；示例与练习代码采用 MIT 许可证，可自由用于你自己的任何项目。 / The lessons and handouts are licensed under CC BY-NC-SA 4.0 (free for non-commercial teaching and learning, with attribution and share-alike); the code is under the MIT License — use it in your own projects freely.

---

## 三、仓库门面（建仓时直接填）

**Description（一行，中英双语）：**
> 零基础 Python：边学边做 — 8 讲可运行的 Jupyter 笔记本，看一小段、敲一格代码｜Python from Zero: a hands-on beginner course in 8 runnable Jupyter notebooks, by Mr. Liu (Binghan & Friends)

**Topics / tags：**
`python` `python-tutorial` `beginner-friendly` `jupyter-notebook` `google-colab` `learn-by-doing` `python-course` `chinese` `education` `numpy` `pandas`

**Website 栏：** 填本站课程页（pybl1994.github.io 的 Learning Resources → Computing → 本课），两边互链。

---

## 四、迁移清单（拍板后执行）

1. ✅ Binghan 已确认：仓库名 `mr-liu-python` + 双许可证（2026-12-23）。
2. ✅ Binghan 已在 github.com/new 手动建好空公开仓 `pybl1994/mr-liu-python`（2026-12-23，已核验为空仓）。
   ✅ 授权卡点已解除：Binghan 已在 GitHub App 安装设置里把新仓加入 Repository access（2026-12-23），推送随后成功（见第 3 步）。
3. ✅ 推入教程包本体：2026-12-23 授权范围补上后重推成功（提交 `08e6b2ef`，40 个 UTF-8 文本文件、3.44 MiB，远端文件树 40/40 核对、blob SHA 抽查 4/4 一致）：8 本 .ipynb、讲义 md、速查表、html 预览、README、STYLE_GUIDE、CREDITS、COMPARISON、本方案、LICENSE、LICENSE-CODE 等（连接器快照推送只收 UTF-8 文本，**PDF 无法推入仓库**，改随 Release zip 分发）。
   - ⚠️ 推入前检查：`FEEDBACK.md`、`ITERATION_LOG.md`、`TEACHER_RUNBOOK.md` 含教学内部记录——现在 FEEDBACK 还只有模板和版本日志、无学员数据，可随仓公开；**第一位学员的真实反馈进来后，这三个文件应转回私有存放**，仓库只留公开版 README/CREDITS。
   - 同步把 CREDITS.md 末尾"本教程自身的授权【待确认】"替换为已定许可证。
4. ⏳ 打第一个 Release（v7）附全套打包下载：连接器无建 Release/打 tag/设 topics 的工具，属 Binghan 网页端操作；标题、正文、Description、Website、Topics 的粘贴文案已全部写入 `RELEASE_NOTES.md`，zip 已备于 `release/mr-liu-python-v7.zip`。
5. ✅ 改站点 `data/courses.js`：已完成（提交 `8e1617cc`）——文档区 18 → 19 条，新增仓库主页入口，17 条改指新仓 blob 页并关预览，全集在线版留站内一份；新仓各文件页已逐类实抓验证可达。注：站点 Pages 对本轮连续提交的部署刷新在收尾时尚未在线上抓取中体现（仓库侧 SHA 已核对），待部署完成后复查。
6. ✅ 验证后删除站内 `assets/documents/python/` 的重文件：已完成（17 个删除提交）——仅保留 `tutorial-all-in-one.html`，该目录 3.3 MB → 0.67 MB，远端复查无误。
7. （可并行）全集 HTML 按模块拆成 8 个小页治卡顿——这是独立于拆仓的提速动作。
8. ✅ 按惯例写会话日志进站点仓库 `logs/` 并登记（`logs/shell-log-2026-12-23-python-tutorial-repo-split.md`，提交 `e1d44539`）。
