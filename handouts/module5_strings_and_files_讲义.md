# Module 5: Strings and the Idea of Files

Treat a string as a row of characters, then get clear on what a file is — the next module handles real tables, and both of these are the groundwork. Time needed: about 1–1.5 hours.

How this module is laid out: every new tool gets a small **Example** right after it is introduced — do those as you go. At the end, **In-class practice （课堂练习）** is done in the lesson, and **Homework practice （课后作业）** is about 15 minutes after class, plus one optional challenge.

## Lesson video

> 🎬 No recording for this module yet — the link will be added here after it is taught. If there is no link, skip this cell and start from the explanations below.

## A string is a row of characters

Same idea as a list: a row of characters （字符）, each with a position counted from 0; you can take a single one, slice, and use `len()`. You already know half of this:

```python
word = "Python"
print(word[0])      # P
print(word[-1])     # n
print(word[0:3])    # Pyt（包含开头，不包含结尾）
print(len(word))    # 6
```

### Example 1: indexing and slicing — predict first, then run

**Problem:** `name = "Jupiter"`. Before you run anything, guess in a comment: what is `name[0]`, what is `name[-1]`, and what does `name[0:3]` give? Then fill in the scaffold and run it to check your guesses.

```python
# ✏️ Example 1：取字符和切片（先在注释里写下你的预测，再动手）
# 我的预测：first 是 ___，last 是 ___，head3 是 ___
# TODO 1：把 name 的第一个字符存进 first（提示：编号从 0 开始）
# TODO 2：把最后一个字符存进 last（提示：-1 就是最后一个）
# TODO 3：把前三个字符存进 head3（提示：切片含头不含尾）
name = "Jupiter"
first = None      # ← 改这一行
last = None       # ← 改这一行
head3 = None      # ← 改这一行
print(first, last, head3)
```

```python
# 🧪 自检：做完 Example 1 后运行这一格
# ⏳=还没做完，❌=还差一点，✅=通过
try:
    if first is None or last is None or head3 is None:
        print("⏳ Not yet — 还没完成：三个变量里还有 None，先把 Example 1 的三个 TODO 补完。")
    else:
        assert first == "J", f"first 现在是 {first}，应是 'J'——编号从 0 开始，第一个是 name[0]"
        assert last == "r", f"last 现在是 {last}，应是 'r'——最后一个用 name[-1]"
        assert head3 == "Jup", f"head3 现在是 {head3}，应是 'Jup'——切片 [0:3] 含头不含尾，取编号 0、1、2"
        print("✅ Passed — 自检通过：取字符和切片对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 Example 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认 Example 1 那一格能正常运行，再回来运行自检。")
```

## String methods

The usage is `string.tool()`. The ones used most:

- `.upper()` / `.lower()`: to upper / lower case
- `.strip()`: remove spaces at both ends — used every day on input and file data
- `.replace(a, b)`: replace a with b
- `.split()`: cut into a list at a separator — especially important, remember this one
- `"separator".join(list)`: glue a list back into a string, the reverse of split

```python
s = "  Hello, Python World  "
print(s.strip())                    # 去掉两头空格
print(s.strip().lower())            # 还可以连着用
print(s.replace("Python", "世界"))
words = "找数据,学编程,看星星".split(",")
print(words)                        # 切成了列表
print(" / ".join(words))           # 再拼回去
```

### Example 2: string methods — clean it, split it, glue it back

**Problem:** `raw = "  Mars, Venus, Jupiter  "` is messy data: spaces at both ends, items separated by ", ". First `strip()` the ends off and `split` it into a list `planets_list`; then `join` the list back into one string `joined`, with " / " between the items.

```python
# ✏️ Example 2：字符串方法三连（strip / split / join）
# TODO 1：先 strip 去掉 raw 两头空格，再用 split(", ") 切开，存进 planets_list
#         （提示：分隔符是「逗号 + 空格」，少了空格，切出来的每项前面会带空格）
# TODO 2：用 " / ".join(planets_list) 拼回去，存进 joined
raw = "  Mars, Venus, Jupiter  "
planets_list = None   # ← 改这一行
joined = None         # ← 改这一行
print(planets_list)
print(joined)
```

```python
# 🧪 自检：做完 Example 2 后运行这一格
# ⏳=还没做完，❌=还差一点，✅=通过
try:
    if planets_list is None or joined is None:
        print("⏳ Not yet — 还没完成：两个变量里还有 None，先把 Example 2 的两个 TODO 补完。")
    else:
        assert planets_list == ["Mars", "Venus", "Jupiter"], f"planets_list 现在是 {planets_list}，应是 ['Mars', 'Venus', 'Jupiter']——若每项前面带空格，是分隔符少了空格：用 split(\", \")，或先 strip 再切"
        assert joined == "Mars / Venus / Jupiter", f"joined 现在是 {joined}，应是 'Mars / Venus / Jupiter'——用 \" / \".join(planets_list)"
        print("✅ Passed — 自检通过：strip、split、join 三连对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 Example 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认 Example 2 那一格能正常运行，再回来运行自检。")
```

## Pulling information out of a sentence

Data often shows up as text first. Take the email `astro_fan@example.com`: the username and the domain hide on the two sides of the `@`, and `split` is the knife that takes it apart:

**Problem:** In the email astro_fan@example.com, the part before the @ is the username and the part after it is the domain. Split the two parts out and print each one.

```python
# ✏️ 先自己试：拆邮箱
# 提示 1：split("@") 一刀把字符串拆成两段
# 提示 2：两段能一次接住：两个变量用逗号并排写在 = 左边（模块 3 拆元组时见过）
email = "astro_fan@example.com"
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
email = "astro_fan@example.com"
username, domain = email.split("@")
print("用户名：", username)
print("域名：", domain)

sentence = "Python is fun and Python is powerful"
print("这句话有", len(sentence.split()), "个词")
print("'Python' 出现了", sentence.count("Python"), "次")
```

## What a file is

Real data — a year of temperatures, a catalogue of ten thousand planets — can't be typed into code by hand; it lives in files （文件）. This module only sets up the idea; we won't really read or write local files. Remember three things:

1. A file is one long string of characters sitting on a disk; it doesn't vanish when nothing is running it;
2. CSV is the most common shape: one record per line, columns separated by commas, and you can open it in a text editor and look;
3. Reading a file means reading that string of characters in, then splitting it by lines and by commas with `split` — which you just learned.

Below, a triple-quoted string stands in for a CSV file, and you'll take it apart by hand:

**Problem:** A piece of CSV text, `csv_text`, is ready in the practice cell below. Take it apart: collect each day's high temperature into a list, then work out the average high and print it.

```python
# ✏️ 先自己试：亲手拆一份 CSV
# 提示 1：先按 "\n" 把整段文字拆成一行一行
# 提示 2：第一行是表头，用 [1:] 跳过它
# 提示 3：每行再按 "," 拆开，第 2 列（编号 1）是最高温；拆出来的是文字，算之前要 int()
csv_text = """日期,最高温,最低温
周一,21,14
周二,23,15
周三,19,12
周四,25,16"""
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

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

Taking a file apart = splitting strings + loops + type conversion — all things you've learned. Next module, Pandas turns this whole routine into a ready-made tool that reads an entire table in one line.

## In-class practice （课堂练习）

Do these in the lesson, with the teacher nearby (Exercises 1 and 2, about 25 minutes in total).

**Exercise 1:** Count how many times each word appears in the sentence below, store the counts in a dictionary and print it. Hint: `split()` the words first, then loop and count into the dictionary.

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
    print("✅ Passed — 自检通过：词频统计做对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 2:** Parse a mock CSV of observation records and work out the average brightness (the last column).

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
    print("✅ Passed — 自检通过：CSV 解析和平均亮度都对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

## Homework practice （课后作业）

After class, on your own (Exercises 3 and 4, about 15 minutes in total). Exercise 5 is an optional challenge （选做）. If one exercise keeps you stuck for more than 10 minutes, check the hints, write down where you got stuck, and bring the question to the next lesson.

**Exercise 3: slicing three ways.** Practise on `"astronomy"`: take the first 3 letters, the last 2 letters, and the middle that's left after removing both ends; store each in a variable and print them.

```python
# ✏️ 练习 3：切片三连
word = "astronomy"
first3 = ""                   # ← 改成切片：前 3 个字母
last2 = ""                    # ← 改成切片：最后 2 个字母
mid = ""                      # ← 改成切片：去掉第一个和最后一个
print(first3, last2, mid)
# 检验：应得到 ast my stronom
```

```python
# 🧪 自检（选做）：做完练习 3 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert first3 == 'ast', f"first3 现在是 '{first3}'，应是 'ast'——前 3 个字母是 word[:3]"
    assert last2 == 'my', f"last2 现在是 '{last2}'，应是 'my'——最后 2 个字母是 word[-2:]"
    assert mid == 'stronom', f"mid 现在是 '{mid}'，应是 'stronom'——去掉头尾是 word[1:-1]"
    print("✅ Passed — 自检通过：三段都切对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 3 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 4: turn a word around.** A slice has a third position, the step; a negative step walks backwards: `word[::-1]` reverses the whole string. Use it to reverse `"Python"` and store the result in a variable.

```python
# ✏️ 练习 4：倒着写
word = "Python"
backwards = ""                # ← 改成 word 的倒序切片
print(backwards)
# 检验：应得到 nohtyP
```

```python
# 🧪 自检（选做）：做完练习 4 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert backwards == 'nohtyP', f"backwards 现在是 '{backwards}'，应是 'nohtyP'——倒序切片是 word[::-1]，三个位置：开始、结束、步长 -1"
    print("✅ Passed — 自检通过：倒过来了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 5 (challenge): a Caesar cipher.** Shift each letter n places forward in the alphabet, wrapping back to the start when you run off the end: a shifted by 1 becomes b, z shifted by 1 becomes a. Two new tools, used just as shown: `ord(letter)` turns a letter into a number (`ord("a")` is 97), and `chr(number)` turns it back. Shifting `"cheer"` by 7 should give `"jolly"`.

```python
# ✏️ 练习 5：凯撒加密
# 做法：字母编号先减 97 变成 0–25，挪 n 位后对 26 取余（绕回开头），再加 97 变回字母
# TODO：补全 rotate_word：循环 word 的每个字母，逐个挪位、拼进 result
def rotate_word(word, n):
    result = ""
    for ch in word:
        pass                  # ← 把 pass 换成：算出挪位后的字母，拼到 result 后面
    return result

print(rotate_word("cheer", 7))    # 检验：应得到 jolly
print(rotate_word("melon", -10))  # 检验：应得到 cubed
```

```python
# 🧪 自检（选做）：做完练习 5 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert rotate_word('cheer', 7) == 'jolly', f"rotate_word('cheer', 7) 现在得到 '{rotate_word('cheer', 7)}'，应是 'jolly'——检查挪位公式：chr((ord(ch) - 97 + n) % 26 + 97)"
    assert rotate_word('melon', -10) == 'cubed', f"rotate_word('melon', -10) 现在得到 '{rotate_word('melon', -10)}'，应是 'cubed'——负数挪位也要靠 % 26 绕回来"
    print("✅ Passed — 自检通过：加密和绕回都对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Common errors

- `ValueError: invalid literal for int()`: you tried to convert text that isn't a number — a header row, for instance. When parsing, skip the header first.
- Changing one character of a string: `word[0] = "p"` raises an error. Strings are read-only; to change one, build a new string.
- Forgetting to convert types: what you split out is always a string, and `"21" + "14"` is `"2114"`. Convert with `int()` before you calculate.

## Checklist

- [ ] I can take single characters from a string and slice it
- [ ] I can use strip / replace / split / join
- [ ] I know what a file is and what CSV looks like
- [ ] I can parse a mock CSV into numbers and do statistics on it
- [ ] I finished the in-class practice (Exercises 1–2)
- [ ] I finished the homework practice (Exercises 3–4; Exercise 5 optional)
- [ ] (Optional) I ran the self-check cells

Next module: Module 6, NumPy and Pandas.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

**Example 1**:

```python
first = name[0]     # J
last = name[-1]     # r
head3 = name[0:3]   # Jup
```

**Example 2**:

```python
planets_list = raw.strip().split(", ")   # ['Mars', 'Venus', 'Jupiter']
joined = " / ".join(planets_list)        # Mars / Venus / Jupiter
```

**Exercise 1**:

```python
text = "to see or not to see that is the question"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1
print(counts)   # {'to': 2, 'see': 2, 'or': 1, 'not': 1, 'that': 1, 'is': 1, 'the': 1, 'question': 1}
```

`counts.get(w, 0)` is the counting idiom (you learned `.get()` in Module 3): the first time a word appears, it isn't in the dictionary yet, so you take the default 0 and add 1; after that, it's the existing count plus 1.

**Exercise 2**:

```python
values = []
for line in obs.split("\n")[1:]:
    values.append(float(line.split(",")[1]))
print("亮度等级：", values)
print("平均：", sum(values) / len(values))   # 约 1.025
```

**Exercise 3**:

```python
first3 = word[:3]     # ast
last2 = word[-2:]     # my
mid = word[1:-1]      # stronom
```

**Exercise 4**:

```python
backwards = word[::-1]   # nohtyP
```

**Exercise 5**:

```python
def rotate_word(word, n):
    result = ""
    for ch in word:
        new_ch = chr((ord(ch) - 97 + n) % 26 + 97)
        result = result + new_ch
    return result
```

`% 26` is the key: go past z and you wrap back to a, and the same wrap works when n is negative.

</details>
