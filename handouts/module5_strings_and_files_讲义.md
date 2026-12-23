# 模块 5：字符串与文件概念

把字符串当一排字符处理，再搞清文件是什么——下一讲处理真实表格，全靠这两样打底。预计用时：约 1–1.5 小时。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 字符串就是一排字符

和列表一个道理：一排字符，每个占一个编号，从 0 开始，能取单个、能切片、能 `len()`。你已经会一半了：

```python
word = "Python"
print(word[0])      # P
print(word[-1])     # n
print(word[0:3])    # Pyt（包含开头，不包含结尾）
print(len(word))    # 6
```

## 字符串的方法

用法是 `字符串.工具名()`。最常用的几个：

- `.upper()` / `.lower()`：变大写 / 小写
- `.strip()`：去两头空格，处理输入和文件数据天天用
- `.replace(a, b)`：把 a 换成 b
- `.split()`：按分隔符切开成列表——特别重要，记住它
- `"分隔符".join(列表)`：把列表拼回字符串，split 的反操作

```python
s = "  Hello, Python World  "
print(s.strip())                    # 去掉两头空格
print(s.strip().lower())            # 还可以连着用
print(s.replace("Python", "世界"))
words = "找数据,学编程,看星星".split(",")
print(words)                        # 切成了列表
print(" / ".join(words))           # 再拼回去
```

## 从一句话里拆信息

数据常先以文字出现。比如邮箱 `astro_fan@example.com`，用户名和域名藏在 `@` 两边，`split` 就是拆信息的刀：

```python
email = "astro_fan@example.com"
username, domain = email.split("@")
print("用户名：", username)
print("域名：", domain)

sentence = "Python is fun and Python is powerful"
print("这句话有", len(sentence.split()), "个词")
print("'Python' 出现了", sentence.count("Python"), "次")
```

## 文件是什么

真实数据——一年的气温、一万颗行星的目录——不可能手敲进代码，都存在文件里。这一讲只立概念，不真读写本地文件。记三件事：

1. 文件就是一长串字符，躺在磁盘上，不运行也不会消失；
2. CSV 最常见：一行一条记录，列之间用逗号隔开，记事本能打开看；
3. 读文件就是把这串字符读进来，用 `split` 按行、按逗号拆开——你刚学会。

下面拿三引号字符串冒充一份 CSV，亲手拆一遍：

```python
csv_text = """日期,最高温,最低温
周一,21,14
周二,23,15
周三,19,12
周四,25,16"""

lines = csv_text.split("\n")        # 先按"换行"拆成一行一行
print("表头：", lines[0])

temps_high = []
for line in lines[1:]:              # 跳过表头，从数据行开始
    parts = line.split(",")         # 再按逗号拆开每一行
    temps_high.append(int(parts[1]))   # 第 2 列是最高温，别忘了 int() 转换

print("每天最高温：", temps_high)
print("平均最高温：", sum(temps_high) / len(temps_high))
```

拆文件 = 拆字符串 + 循环 + 类型转换，全是学过的。下一讲的 Pandas 把这套做成现成工具，一行读完一整张表。

## 自己试试

**练习 1：** 数下面这句话里每个词出现几次，存进字典打印。提示：先 `split()` 切词，再循环往字典里数。

```python
# ✏️ 练习 1：词频统计
text = "to see or not to see that is the question"
counts = {}
for w in text.split():
    pass                      # ← pass 是「先占位、什么都不做」；把这一行换成计数：
                              #   把词 w 在 counts 里的次数加 1
                              #   （提示：.get(w, 0) 表示「有这个词就取已有次数，没有就当 0」，模块 3 讲过）
print(counts)
# 检验："to" 和 "see" 应各出现 2 次，其余 1 次
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert counts.get("to") == 2, f"counts 里 'to' 现在是 {counts.get('to')}，应该是 2——检查循环里计数那行写对没有"
    assert counts.get("see") == 2, f"counts 里 'see' 现在是 {counts.get('see')}，应该是 2"
    print("✅ 自检通过：词频统计做对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 2：** 解析一份模拟观测记录 CSV，算平均亮度（最后一列）。

```python
# ✏️ 练习 2：解析观测记录 CSV
obs = """星名,亮度等级
织女星,0.0
牛郎星,0.8
天津四,1.3
北极星,2.0"""
values = []
for line in obs.split("\n")[1:]:     # [1:] 跳过表头
    pass                              # ← 把 pass 换掉：把每行按逗号拆开，
                                      #   把第 2 列转成小数（float），再 append 进 values
print("亮度等级：", values)
# TODO：再打印平均亮度（总和 ÷ 个数），应约为 1.025
```

```python
# 🧪 自检（选做）：做完练习 2 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert len(values) == 4, f"values 里现在有 {len(values)} 个数，应该是 4 个（表头不算）——检查循环有没有跳过表头、每行有没有 append"
    assert abs(sum(values) / len(values) - 1.025) < 0.001, f"平均亮度现在是 {sum(values) / len(values)}，应约为 1.025——检查取的是不是第 2 列、有没有 float() 转换"
    print("✅ 自检通过：CSV 解析和平均亮度都对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

## 常见报错

- `ValueError: invalid literal for int()`：把不是数字的文字拿去转数字，比如表头。解析时先跳过表头。
- 改字符串里的一个字：`word[0] = "p"` 会报错。字符串只读，想改只能拼个新的。
- 忘了转类型：拆出来的永远是字符串，`"21" + "14"` 是 `"2114"`。先 `int()` 再算。

## 自查清单

- [ ] 我会取字符串的单字和切片
- [ ] 我会 strip / replace / split / join
- [ ] 我知道文件是什么、CSV 长什么样
- [ ] 我能把模拟 CSV 解析成数字做统计
- [ ] 两个练习做完了
- [ ] （选做）我跑了自检格

下一讲：模块 6，NumPy 与 Pandas。

## 参考答案（先自己做，再看）

卡住 10 分钟再展开，看完合上，自己重写一遍。照抄等于没练。
<details>
<summary>点开看参考答案</summary>

**练习 1**：

```python
text = "to see or not to see that is the question"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1
print(counts)   # {'to': 2, 'see': 2, 'or': 1, 'not': 1, 'that': 1, 'is': 1, 'the': 1, 'question': 1}
```

`counts.get(w, 0)` 是计数惯用法（模块 3 学过 `.get()`）：词第一次出现时字典里还没有它，取默认值 0 再加 1；之后就是已有次数加 1。

**练习 2**：

```python
values = []
for line in obs.split("\n")[1:]:
    values.append(float(line.split(",")[1]))
print("亮度等级：", values)
print("平均：", sum(values) / len(values))   # 约 1.025
```

</details>
