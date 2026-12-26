# Module 2: Conditions and Loops

Conditions （条件） let a program decide; loops （循环） let it repeat work. Time needed: about 1.5–2 hours.

How this module is laid out: the warm-ups and the small practice right after each new idea (**Examples**) were done in class in Lesson 2. At the end, **In-class practice （课堂练习）** (Exercise 1) was also finished in class; **Homework practice （课后作业）** is tonight's work — about 30 minutes of must-do exercises, the rest are optional （选做）.

## Lesson video

> 🎬 Lesson 2 recording (Module 2): https://meeting.tencent.com/crm/lJePzYWP3b
> Password （密码）: 2AQK
> The link stays valid until the date shown on the Tencent Meeting page （链接有效期以腾讯会议页面为准）. After it expires, ask the teacher for a new link （过期后找老师要新链接）.

## Warm-up: five quick questions from Lesson 1

All five warm-ups were done in class in Lesson 2 （已在课堂完成） — if you did them in class, you do not need to redo them tonight.

Before the new material, five short questions on Lesson 1: variable（变量）, the four types, arithmetic, f-strings, `input()` and reading an error（报错）. About ten minutes. Where your answer goes, the scaffold holds `None` — `None` means "not done yet", and the self-checks read it that way.

**Warm-up 1: four boxes, four types.** Fill four variables — an integer（整数）, a float（小数）, a string（字符串） and a boolean（布尔值） — then check them with `type()`. On the first line you fill in, add a short comment（注释） saying what you put there.

```python
# ✏️ Warm-up 1：四个盒子，四种类型
# TODO：1) a 填一个整数（比如你的幸运数字），并在这一行写一句注释，说清你填的是什么
#       2) b 填一个小数
#       3) c 填一个字符串（你的名字或昵称，要带引号）
#       4) d 填一个布尔值（True 或 False）
a = None
b = None
c = None
d = None
print(type(a), type(b), type(c), type(d))
```

```python
# 🧪 自检（选做）：做完热身 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert not (a is None or b is None or c is None or d is None), "还有变量是 None——四个都要换成你自己的值（None 表示还没做）"
    assert type(a) is int, f"a 现在是 {type(a).__name__}，应是 int——整数不带小数点、不用引号"
    assert type(b) is float, f"b 现在是 {type(b).__name__}，应是 float——小数要带小数点，比如 3.5"
    assert type(c) is str, f"c 现在是 {type(c).__name__}，应是 str——字符串要带引号"
    assert type(d) is bool, f"d 现在是 {type(d).__name__}，应是 bool——只能是 True 或 False，不带引号"
    print("✅ Passed — 自检通过：四种类型都填对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行热身 1 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Warm-up 2: splitting 347 minutes.** A practice log is kept in minutes. Work out how many whole hours 347 minutes makes, how many minutes are left over, and what 2¹⁰ is. Three operators from Lesson 1 do all of it: `//`, `%`, `**`.

```python
# ✏️ Warm-up 2：拆 347 分钟
# TODO：把三个 None 换成算式（提示：整除用 //，余数用 %，次方用 **）
total_minutes = 347
hours = None          # ← 347 分钟里有几个整小时
leftover = None       # ← 拆完还剩几分钟
power = None          # ← 2 的 10 次方
print(f"{total_minutes} 分钟 = {hours} 小时 {leftover} 分钟；2 的 10 次方是 {power}")
```

```python
# 🧪 自检（选做）：做完热身 2 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert not (hours is None or leftover is None or power is None), "还有 None 没换成算式——三个都要填（None 表示还没做）"
    assert hours == total_minutes // 60, f"hours 现在是 {hours}，应是 {total_minutes // 60}——整小时用 // 整除"
    assert leftover == total_minutes % 60, f"leftover 现在是 {leftover}，应是 {total_minutes % 60}——剩下的分钟用 % 取余数"
    assert power == 2 ** 10, f"power 现在是 {power}，应是 {2 ** 10}——次方用 **"
    print("✅ Passed — 自检通过：//、%、** 都用对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行热身 2 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Warm-up 3: build one sentence.** Strings join with `+` and repeat with `*`; an f-string fits variables into text. Set your name, repeat a cheer word, and let the f-string do the joining.

```python
# ✏️ Warm-up 3：拼一句话
# TODO：1) name 换成你的名字（字符串，带引号）
#       2) cheer 把 "加油" 重复 3 次（字符串 * 数字）
#       3) line 用 f-string 拼成：我叫__，加油加油加油！（把 name 和 cheer 填进 { }）
name = None
cheer = None
line = None
print(line)
```

```python
# 🧪 自检（选做）：做完热身 3 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert not (name is None or cheer is None or line is None), "还有 None 没填——三个都要换成你的值（None 表示还没做）"
    assert cheer == "加油" * 3, f"cheer 现在是 {cheer!r}，应是 '加油' 重复 3 次——字符串重复用 *"
    assert line == f"我叫{name}，{cheer}！", f"line 现在是 {line!r}，应是 f-string 拼出的「我叫{name}，{cheer}！」——引号前加 f，变量用 {{ }} 包住"
    print("✅ Passed — 自检通过：这句话拼对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行热身 3 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Warm-up 4: talk to the program again.** Ask for a height in centimetres with `input()`, then convert what comes back — that step is type conversion（类型转换）, because `input()` always gives back a string. The scaffold keeps the `try/except` fallback from Lesson 1, so this cell also runs where typing isn't possible.

```python
# ✏️ Warm-up 4：和程序对话
# TODO：把 height_cm 的 None 换成 int(cm_text)
# 在 Colab 里运行后会出现输入框，打字回车即可；
# 如果环境没法输入（比如自动运行），except 会兜底用 165，程序不会卡死。
try:
    cm_text = input("请输入你的身高（厘米）：")
except EOFError:
    cm_text = "165"
height_cm = None      # ← 改这一行
print(f"你的身高是 {height_cm} 厘米")
```

```python
# 🧪 自检（选做）：做完热身 4 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert height_cm is not None, "height_cm 还是 None——先把热身 4 的 TODO 那一行换成 int(cm_text)（None 表示还没做）"
    assert type(height_cm) is int, f"height_cm 现在是 {type(height_cm).__name__}，应是 int——input 拿回来的永远是字符串，要用 int() 转"
    assert height_cm == int(cm_text), "height_cm 和输入的数字对不上——它应该正好是 int(cm_text)"
    print(f"✅ Passed — 自检通过：输入和转换都对了，身高 {height_cm} 厘米！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行热身 4 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Warm-up 5: read the error, fix the error.** The next cell has one mistake on purpose: a name is spelled wrong. Run it — it stops with a real error （报错）, shown in red; that is meant to happen. Read the last line of the error: the error type is right there. Then, in the cell after it, fill in the type's name and rebuild the sentence with the name spelled right.

```python
# ✏️ Warm-up 5（第一格）：读报错
# 下面先故意把 score 拼成 scroe。运行这一格——它会真的报错、停下来（红字），这是故意的，不用修这一格。
# 看报错的最后一行：错误类型就写在那一行里，记下来，填到下一格。
score = 88
print(f"我的分数是 {scroe}")        # ← 名字拼错了，故意的
```

```python
# ✏️ Warm-up 5（第二格）：修报错
# 1) error_type 的 None 换成你刚在报错最后一行读到的类型名（字符串，带引号）
# 2) message 的 None 换成用 f-string 拼对的那句话（名字拼对，用 score）
error_type = None     # ← 改这一行
message = None        # ← 改这一行：用 score 拼出 "我的分数是 88"
print(error_type, message)
```

```python
# 🧪 自检（选做）：做完热身 5 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert not (error_type is None or message is None), "还有 None 没填——error_type 和 message 都要换成你的答案（None 表示还没做）"
    assert error_type == "NameError", f"error_type 现在是 {error_type!r}，应是 'NameError'——名字不存在（拼错或没赋值）报的就是这个，看报错的最后一行"
    assert message == f"我的分数是 {score}", f"message 现在是 {message!r}，应是「我的分数是 {score}」——名字拼对后用 f-string 拼"
    print("✅ Passed — 自检通过：报错读对了，也修对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行热身 5 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Conditions: if / elif / else

Water below 0°C is ice, between 0 and 100 it's water, anything else is steam — forks in the road like this are written with `if` / `elif` / `else`. Two rules, no exceptions: a colon `:` after the condition; and the code it controls is indented （缩进） by 4 spaces. Python uses indentation to tell what belongs to what.

**Problem:** The temperature is stored in `temp`: below 0 print 「冰」, between 0 and 100 print 「液态水」, otherwise print 「水蒸气」.

```python
# ✏️ 先自己试：判断水是什么状态
# 提示 1：三个分支依次用 if / elif / else
# 提示 2：边界想清楚：小于 0 是冰；小于 100 是液态水；剩下的就是水蒸气
# 提示 3：条件后加冒号，归它管的 print 缩进 4 格
temp = 25
pass   # ← 把 pass 换成你的判断（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
temp = 25
if temp < 0:
    print("冰")
elif temp < 100:
    print("液态水")
else:
    print("水蒸气")
```

Change `temp` to `-5`, `100`, `230` and run again — watch how the output changes.

Comparison symbols: `>`, `<`, `>=`, `<=`, `==` (test whether equal), `!=` (not equal). Combining: `and` (both), `or` (either), `not` (reverse).

The mistake beginners make most: writing `=` where `==` belongs. One tests, the other assigns.

**Problem:** A score is 86: 90 and above is A, 80 and above is B, 60 and above is C, anything else is D. Store the grade in `grade`, then print it.

```python
# ✏️ 先自己试：给分数定等级
# 提示 1：从高往低写：先 if 90 以上，再 elif 80 以上、60 以上，最后 else
# 提示 2：每个分支只给 grade 赋值，四条线比完，最后一行统一 print
score = 86
pass   # ← 把 pass 换成你的判断（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
score = 86
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "D"
print(f"成绩 {score} 分，等级 {grade}")
```

## The for loop: do it once for each one

Read it like this: "for each thing in this collection, do what's below." `range(5)` gives 0, 1, 2, 3, 4 — it starts at 0 and stops before 5, first included, last excluded (Module 3 will meet this again).

```python
for i in range(5):
    print(f"这是第 {i + 1} 次举手")
```

**Range practice 1: count with `range(n)`.** `range(5)` hands over 0, 1, 2, 3, 4 — starts at 0, stops before the number you give. Hints: a variable can be overwritten every round — whatever survives the loop is the last value; for counting, keep a box that starts at 0 and add 1 each round.

```python
# ✏️ range 练习 1：range(n) 数数
# TODO：写一个 for 循环，走遍 range(6) 的每个数：
#       1) 每个数打印一行
#       2) 把最后一个数存进 last；把一共有几个数存进 how_many（用一个从 0 开始的计数变量数）
last = None
how_many = None
# 在下面写你的循环：
pass
```

```python
# 🧪 自检（选做）：做完 range 练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert not (last is None or how_many is None), "last 或 how_many 还是 None——循环还没写完（None 表示还没做）"
    assert last == 5, f"last 现在是 {last}，应是 5——range(6) 从 0 开始、到 6 之前停，最后一个是 5"
    assert how_many == 6, f"how_many 现在是 {how_many}，应是 6——range(6) 一共吐 6 个数（0 到 5）"
    print("✅ Passed — 自检通过：range(6) 的头、尾、个数都对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 range 练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Range practice 2: start where you like.** `range(3, 8)` gives 3, 4, 5, 6, 7 — starts at the first number, stops before the second. The adding-up trick from the next section works here: prepare a box at 0, add each number in.

```python
# ✏️ range 练习 2：range(开始, 结束)
# TODO：先把 total 的 None 换成 0，再写 for 循环走遍 range(5, 12)，把每个数加进 total
total = None
# 在下面写你的循环：
pass
```

```python
# 🧪 自检（选做）：做完 range 练习 2 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert total is not None, "total 还是 None——先把它换成 0，再在循环里逐个加（None 表示还没做）"
    assert total == 56, f"total 现在是 {total}，应是 56——range(5, 12) 是 5 到 11（12 不包含在内），加起来是 56"
    print("✅ Passed — 自检通过：5 + 6 + … + 11 = 56，对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 range 练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Range practice 3: predict first, then run.** Don't run anything yet. For `range(3, 10)`, write down your prediction（预测） first: the first number, the last number, and how many numbers there are. Then run the checking cell and compare.

```python
# ✏️ range 练习 3：先预测，再运行
# 先填预测，不要偷看下面的检查格：
first = None    # ← range(3, 10) 吐出的第一个数
last = None     # ← 最后一个数
how_many = None # ← 一共有几个数
```

```python
# 检查格：运行这一格，看 range(3, 10) 实际吐出的数，和你预测的对一对
for n in range(3, 10):
    print(n, end=" ")
print()
```

```python
# 🧪 自检（选做）：做完 range 练习 3 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert not (first is None or last is None or how_many is None), "预测还没填完——三个都要写上你的猜测（None 表示还没做）"
    assert first == 3, f"first 现在是 {first}，应是 3——range 从给的第一个数开始"
    assert last == 9, f"last 现在是 {last}，应是 9——到 10 之前停，所以最后一个是 9，不是 10"
    assert how_many == 7, f"how_many 现在是 {how_many}，应是 7——3,4,5,6,7,8,9 一共 7 个"
    print("✅ Passed — 自检通过：预测全中！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 range 练习 3 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

Adding up: keep a box that starts at 0 and add to it every round. Below we work out 1 + 2 + … + 100:

**Problem:** Work out 1 + 2 + … + 100 and print the result.

```python
# ✏️ 先自己试：算 1 + 2 + … + 100
# 提示 1：先备一个盒子 total = 0
# 提示 2：1 到 100 是 range(1, 101)，别漏了头尾
# 提示 3：每轮把 n 加进 total：total = total + n
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
total = 0
for n in range(1, 101):      # range(1, 101) 是 1 到 100
    total = total + n        # 每轮把 n 加进 total
print(total)                 # 5050 —— 高斯小时候算的就是这道题
```

### The step in range

`range(start, stop, step)`: the step （步长） is how much you count by each time. `range(2, 21, 2)` walks through the even numbers; give the step a negative value and it counts down:

```python
for n in range(2, 21, 2):        # 步长 2：只走偶数
    print(n, end=" ")
print()                          # 打印一个空行，换行

for n in range(10, 0, -1):       # 步长 -1：倒计时
    print(n, end=" ")
print()
```

**Range practice 4: steps, forwards and backwards.** The step （步长） says how far to jump each time; a negative step counts down. In both loops below, let a variable be overwritten each round — what survives is the last number.

```python
# ✏️ range 练习 4：步长
# TODO：1) 写循环走遍 range(1, 20, 3)，把最后一个数存进 last_up
#       2) 写循环走遍 range(10, 0, -2)，把最后一个数存进 last_down
last_up = None
last_down = None
# 在下面写你的两个循环：
pass
```

```python
# 🧪 自检（选做）：做完 range 练习 4 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert not (last_up is None or last_down is None), "last_up 或 last_down 还是 None——两个循环还没写完（None 表示还没做）"
    assert last_up == 19, f"last_up 现在是 {last_up}，应是 19——range(1, 20, 3) 是 1,4,7,10,13,16,19（下一个 22 超过 20，停）"
    assert last_down == 2, f"last_down 现在是 {last_down}，应是 2——range(10, 0, -2) 是 10,8,6,4,2（到 0 之前停）"
    print("✅ Passed — 自检通过：正步长和负步长的落点都对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 range 练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

### enumerate: carry the position along

When you want the item and its position together, use `enumerate` — it hands you both:

```python
planets = ["水星", "金星", "地球", "火星"]
for i, name in enumerate(planets):
    print(f"第 {i + 1} 颗：{name}")   # i 从 0 开始，说给人听时 +1
```

**Enumerate practice: where does it sit?** `enumerate` hands you the position and the item together. Find where 「木星」 sits in the list — counting from 1, the way you'd say it to a person.

```python
# ✏️ enumerate 练习：找位置
# TODO：用 enumerate 走一遍 planets，数到 "木星" 时，把它的位置（从 1 开始数）存进 position
# 提示：enumerate 给的 i 从 0 开始，说给人听要 +1
planets = ["水星", "金星", "地球", "火星", "木星"]
position = None
# 在下面写你的循环：
pass
```

```python
# 🧪 自检（选做）：做完 enumerate 练习 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert position is not None, "position 还是 None——循环还没写完（None 表示还没做）"
    assert position == 5, f"position 现在是 {position}，应是 5——木星是第 5 颗（从 1 数）；如果你得到 4，是忘了把从 0 开始的 i 加 1"
    print("✅ Passed — 自检通过：木星在第 5 个位置！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 enumerate 练习 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Debugging in three steps

1. Read the last line of the error and work out which kind of error it is (Module 0 covered this);
2. Narrow it down: comment out half of the suspicious code and see whether the error is still there;
3. The `print` method: `print()` the in-between values at key points and see for yourself.

Below, step 3 prints out the adding-up process:

```python
total = 0
for n in range(1, 6):          # 先只算 1 到 5，方便观察
    total = total + n
    print(f"加上 {n} 之后，total = {total}")   # ← 调试用的 print，看完可以删掉
print("最终结果：", total)
```

## The while loop: keep going while the condition holds

`for` suits repetition where the count is known; `while` suits not knowing how many rounds — only when to stop:

**Problem:** Count down from 3: each line prints 「倒计时 N」, and after the last number, print 「发射！」.

```python
# ✏️ 先自己试：倒计时
# 提示 1：while 的条件写 countdown > 0
# 提示 2：先打印，再让 countdown 减 1；忘了减，条件永远成立，就是死循环
countdown = 3
pass   # ← 把 pass 换成你的循环（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
countdown = 3
while countdown > 0:
    print(f"倒计时 {countdown}")
    countdown = countdown - 1   # 别忘了让条件越来越接近不成立！
print("发射！")
```

First, name a trap: forget to write `countdown = countdown - 1` and the condition stays true forever — that's an infinite loop （死循环）, and the program looks frozen. If it happens, click the ■ stop button on the left of the code cell.

`break`: leave the loop at once. `continue`: skip this round and go to the next.

```python
for n in range(1, 21):
    if n % 3 == 0:
        continue          # 能被 3 整除的跳过，不打印
    print(n, end=" ")    # end=" " 让打印不换行，并排显示
```

```python
# break 示例：找到第一个既能被 3、又能被 7 整除的数就停
for n in range(1, 101):
    if n % 3 == 0 and n % 7 == 0:
        print("找到了：", n)
        break               # 找到了就立刻跳出循环，不再往下找
```

**Break practice: stop as soon as you've got enough.** Add 1, 2, 3, … one at a time, and the moment the total passes 50, stop with `break`.

```python
# ✏️ break 练习：够了就停
# TODO：写循环：从 1 开始，把每个数加进 total；一旦 total 超过 50 就 break 停下，
#       并把让 total 超过 50 的那个数存进 stopped_at
# 提示：数的来源还是 range；判断"超过 50"用 if（本讲前面讲过）
total = 0
stopped_at = None
# 在下面写你的循环：
pass
```

```python
# 🧪 自检（选做）：做完 break 练习 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert stopped_at is not None, "stopped_at 还是 None——循环还没写完（None 表示还没做）"
    assert stopped_at == 10 and total == 55, f"现在 stopped_at 是 {stopped_at}、total 是 {total}，应是 10 和 55——1 加到 9 是 45，再加 10 变 55，刚超过 50 就停"
    print("✅ Passed — 自检通过：加到 10 停下，total = 55，对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 break 练习 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Continue practice: skip the ones you don't want.** Count the numbers from 1 to 20 that are NOT divisible by 3 — when a number is divisible by 3, skip it with `continue` and don't count it. Guess the answer before you run.

```python
# ✏️ continue 练习：跳过不要的
# TODO：先把 count 的 None 换成 0；再写循环走遍 1 到 20：
#       能被 3 整除的用 continue 跳过（不数），不能的给 count 加 1
count = None
# 在下面写你的循环：
pass
```

```python
# 🧪 自检（选做）：做完 continue 练习 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert count is not None, "count 还是 None——先把它换成 0，再写循环（None 表示还没做）"
    assert count == 14, f"count 现在是 {count}，应是 14——1 到 20 里能被 3 整除的有 6 个（3,6,9,12,15,18），跳过它们，剩下 14 个"
    print("✅ Passed — 自检通过：跳过 6 个，数出 14 个，对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 continue 练习 那一格，再回来运行自检。")
except AssertionError as e:
    if "还没做" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## In-class practice （课堂练习）— done in Lesson 2 （已在课堂完成）

Exercise 1 (leap year) was finished in class, together with the warm-ups and the concept practices above (range 1–2, enumerate, break, continue, the while countdown). If you finished it in class, skip it — tonight's work is the Homework practice section below.

```python
# ✏️ 练习 1：判断闰年，把 year 换几个年份试试（2000 是闰年，1900 不是，2024 是）
# TODO：把 is_leap = False 里的 False 换成闰年判断表达式。规则：
#       能被 400 整除 → 是闰年；能被 4 整除但不能被 100 整除 → 也是闰年。
#       提示：整除用 %，组合条件用 and / or（本讲前面讲过）
year = 2024
is_leap = False               # ← 改这一行
print(f"{year} 年是闰年吗？{is_leap}")
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    expected = (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)
    assert is_leap == expected, f"year 是 {year} 时，is_leap 应该是 {expected}，现在是 {is_leap}——对照 TODO 里的闰年规则检查一下"
    print(f"✅ Passed — 自检通过：{year} 年的闰年判断正确！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Homework practice （课后作业）— tonight （今晚）

Do these in this order. **Must do （必做）, about 30 minutes in total:** first scroll back and finish **Range practice 3 and 4** (they sit right after the range sections above), then **Exercises 5 and 6** below (triangle, Fermat). **Optional （选做）:** Exercises 2, 3, 4 and 7 — the same skills once more; try them only if you still have energy after the must-do ones. If a must-do exercise keeps you stuck for more than 10 minutes, check the hints, write down where you got stuck, and bring the question to the next lesson.

**Exercise 2: a triangle of stars.** Hint: `"⭐" * i` repeats the star i times. Complete the loop so it prints 5 lines, each with one more star than the line above.

```python
# ✏️ 练习 2：星星三角形
# TODO：让每行打印的星星数随 i 增加（提示：文字可以用 * 重复，模块 1 讲过）
for i in range(1, 6):
    print("⭐")               # ← 改这一行
```

**Exercise 3 (challenge):** Print every even number from 1 to 20. Hint: `n % 2 == 0` means n is even.

```python
# ✏️ 练习 3（挑战）：打印 1 到 20 的偶数
# TODO：在循环里加 if 判断，只处理偶数：打印它，并把它加进 evens 名单
#       （evens.append(n) 的意思是「把 n 加到 evens 名单末尾」，模块 3 会细讲，这里照样子用）
#       pass 的意思是「先占个位、什么都不做」，写好判断后把 pass 换掉
evens = []
for n in range(1, 21):
    pass                      # ← 把 pass 换成你的 if 判断、print 和 append
```

```python
# 🧪 自检（选做）：做完练习 3 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert evens == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20], f"evens 现在是 {evens}，应该是 1 到 20 的全部偶数——检查 if 判断是不是只放行偶数、append 有没有写在判断里面"
    print("✅ Passed — 自检通过：1 到 20 的偶数一个不少！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 3 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 3 那一格能正常运行，再回来运行自检。")
```

**Exercise 4 (challenge):** Use a negative step to print the even numbers from 20 down to 2, largest first. Think first: what goes in start, stop and step?

```python
# ✏️ 练习 4：倒着打印偶数
# TODO：把 range(0, 0, 1) 换成正确的开始、结束、步长
for n in range(0, 0, 1):      # ← 改这一行
    print(n, end=" ")
print()
```

### Must do （必做）

Exercises 5 and 6 are tonight's required homework (together with Range practices 3 and 4 above).

**Exercise 5: can three sides make a triangle?** The rule: every side must be shorter than the sum of the other two; if even one side fails, there's no triangle. Run it first with the given 3, 4, 9, then change c to 5 and run again.

```python
# ✏️ 练习 5：三角形判断
# TODO：把 ok = None 换成判断表达式：三条检查用 and 连起来
a = 3
b = 4
c = 9                         # ← 之后可以换成 5 再跑一次
ok = None                     # ← 改这一行（None 表示还没做）
print(f"{a}、{b}、{c} 能拼成三角形吗？{ok}")
# 检验：3、4、9 应得到 False；3、4、5 应得到 True
```

```python
# 🧪 自检（选做）：做完练习 5 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert ok is not None, "ok 还是 None——先把练习 5 的 TODO 那一行换成判断表达式"
    assert ok == ((a < b + c) and (b < a + c) and (c < a + b)), f"ok 现在是 {ok}，和三条边的检查结果对不上——每条边都要比另外两条之和短，三条检查用 and 连起来"
    print("✅ Passed — 自检通过：三角形判断正确！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    if "还是 None" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 6: check Fermat's Last Theorem.** Fermat said: when n is greater than 2, aⁿ + bⁿ = cⁿ has no positive whole-number solutions. Test it with a=2, b=3, c=4, n=3: does the equation hold?

```python
# ✏️ 练习 6：费马大定理
# TODO：把 equal = None 换成判断表达式：a 的 n 次方加 b 的 n 次方，是不是等于 c 的 n 次方
a = 2
b = 3
c = 4
n = 3
equal = None                  # ← 改这一行（None 表示还没做）
print(f"{a}^{n} + {b}^{n} = {a ** n + b ** n}，{c}^{n} = {c ** n}，等式成立吗？{equal}")
# 检验：35 ≠ 64，应得到 False——费马这次没说错
```

```python
# 🧪 自检（选做）：做完练习 6 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert equal is not None, "equal 还是 None——先把练习 6 的 TODO 那一行换成判断表达式"
    assert equal == (a ** n + b ** n == c ** n), f"equal 现在是 {equal}，对不上——判断的是 a ** n + b ** n 是不是等于 c ** n"
    print("✅ Passed — 自检通过：35 ≠ 64，费马大定理这次成立！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    if "还是 None" in str(e):
        print("⏳ Not yet — 还没完成：", e)
    else:
        print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

### Optional （选做）

Exercise 7 is optional — it is the same while countdown you already did in class, one size bigger.

**Exercise 7 (challenge): countdown to launch.** Use `while` to print 10 down to 1, one by one, and finally print 「发射！」. Adapt the while countdown example from earlier in this module.

```python
# ✏️ 练习 7：倒计时发射
n = 10
while n >= 1:
    # TODO 1：在下一行先打印 n，再让 n 减 1（顺序别反）
    n = n - 1
# TODO 2：循环结束后，在这里打印「发射！」（这一行不要缩进）
```

## Common errors

- `IndentationError`: the indentation doesn't line up. Code at the same level must line up on the left.
- A missing colon after a condition: `if temp < 0` must be followed by `:`.
- Mixing up `=` and `==`: inside a condition, always use `==`.

## Checklist

- [ ] I can write if / elif / else, and I know about the colon and indentation
- [ ] I can tell `=` and `==` apart
- [ ] I can add up with for + range, and I can use a step and enumerate
- [ ] I can use while, and I know how to stop an infinite loop
- [ ] When something breaks, I use the three debugging steps
- [ ] I finished the in-class work in Lesson 2 (warm-ups, concept practices, Exercise 1)
- [ ] I finished tonight's homework: Range practices 3–4 and Exercises 5–6 (about 30 minutes)
- [ ] (Optional) I tried the optional exercises (2, 3, 4 and 7)
- [ ] (Optional) I ran the self-check cells

Next module: Module 3, lists and dictionaries.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

**Warm-up 1**:

```python
a = 7            # 我的幸运数字
b = 3.5
c = "小宇"
d = True
print(type(a), type(b), type(c), type(d))
```

**Warm-up 2**:

```python
hours = total_minutes // 60     # 5
leftover = total_minutes % 60   # 47
power = 2 ** 10                 # 1024
```

**Warm-up 3**:

```python
name = "小宇"
cheer = "加油" * 3
line = f"我叫{name}，{cheer}！"
```

**Warm-up 4** (only the TODO line changes; the `try/except` stays as given):

```python
height_cm = int(cm_text)
```

**Warm-up 5**: the error is a `NameError` — `scroe` was never assigned; the name is spelled wrong. Fixed:

```python
error_type = "NameError"
message = f"我的分数是 {score}"
```

**Exercise 1**:

```python
year = 2024
is_leap = (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)
print(f"{year} 年是闰年吗？{is_leap}")
```

Check: 2000 → True; 1900 → False (divisible by 100 but not by 400); 2024 → True.

**Exercise 2**:

```python
for i in range(1, 6):
    print("⭐" * i)
```

**Exercise 3**:

```python
evens = []
for n in range(1, 21):
    if n % 2 == 0:
        print(n)
        evens.append(n)
```

You can also do it in one line with the step from earlier: `range(2, 21, 2)`.

**Exercise 4**:

```python
for n in range(20, 0, -2):   # 从 20 开始，步长 -2，到 0 之前停（所以最后一个是 2）
    print(n, end=" ")
print()
```

**Exercise 5**:

```python
ok = (a < b + c) and (b < a + c) and (c < a + b)
```

All three checks are needed. Checking only the longest side also works (if the longest is shorter than the sum of the other two, the rest follow automatically), but writing all three is steadier.

**Exercise 6**:

```python
equal = a ** n + b ** n == c ** n
```

2³ + 3³ = 35 and 4³ = 64 — not equal. People searched for a counterexample for over three hundred years and never found one; in the end the theorem was proved true.

**Range practice 1**:

```python
how_many = 0
for i in range(6):
    print(i)
    last = i
    how_many = how_many + 1
```

**Range practice 2**:

```python
total = 0
for n in range(5, 12):
    total = total + n
print(total)   # 56
```

**Range practice 3**: `range(3, 10)` gives 3, 4, 5, 6, 7, 8, 9 — first 3, last 9, seven numbers. The one everyone misses: the stop number itself is never included.

**Range practice 4**:

```python
for n in range(1, 20, 3):
    last_up = n
for n in range(10, 0, -2):
    last_down = n
print(last_up, last_down)   # 19 2
```

**Enumerate practice**:

```python
for i, name in enumerate(planets):
    if name == "木星":
        position = i + 1
print(position)   # 5
```

**Break practice**:

```python
total = 0
for n in range(1, 100):
    total = total + n
    if total > 50:
        stopped_at = n
        break
print(total, stopped_at)   # 55 10
```

**Continue practice**:

```python
count = 0
for n in range(1, 21):
    if n % 3 == 0:
        continue
    count = count + 1
print(count)   # 14
```

**Exercise 7**:

```python
n = 10
while n >= 1:
    print(n)
    n = n - 1
print("发射！")
```

</details>
