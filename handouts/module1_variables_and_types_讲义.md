# Module 1: Variables and Data Types

A variable （变量） stores data; the type decides what the data can do. Time needed: about 1–1.5 hours.

How this module is laid out: the main examples are **Examples** (try first, then compare). At the end, **In-class practice （课堂练习）** is done in the lesson, and **Homework practice （课后作业）** is Lesson 1's homework — one challenge exercise, about 15–20 minutes.

## Lesson video

> 🎬 Lesson 1 recording (Modules 0 and 1 taught together): https://meeting.tencent.com/crm/NXpxgp1w0d
> The link expires on 2027-01-23. After that, ask the teacher for a new link.

## What a variable is

A variable is a box with a label on it: `age = 15` puts 15 into the box labelled `age`. The `=` here is assignment （赋值） — put the right side into the left side. It is not "equals" from maths. From then on, when you write `age`, the computer takes out 15 and uses it.

**Problem:** Store the name 「小宇」 in a variable `name` and the age 15 in a variable `age`. Print both variables, then print the age plus 1.

```python
# ✏️ 先自己试：把东西装进盒子，再拿出来用
# 提示 1：赋值写 变量名 = 值，文字加引号、数字不加
# 提示 2：print(age + 1) 能边算边打印
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
name = "小宇"      # 盒子里放文字
age = 15           # 盒子里放整数
print(name)
print(age)
print(age + 1)     # 取出 15，加 1
```

What's in the box can be swapped at any time:

```python
score = 80
print(score)
score = 95        # 把新值放进去，旧值就被替换了
print(score)
```

## The four most common data types

| Type | In Python | Looks like | Holds |
|---|---|---|---|
| Integer （整数） | `int` | `15`, `-3` | Counts, ages |
| Float （小数） | `float` | `3.14`, `-0.5` | Measurements, prices |
| String （字符串） | `str` | `"你好"`, `'abc'` | Text (needs quotes) |
| Boolean （布尔值） | `bool` | `True`, `False` | Yes / no |

Check a type with `type()`:

```python
print(type(15))
print(type(3.14))
print(type("你好"))
print(type(True))
```

## The rules of arithmetic

Besides `+`, `-`, `*`, `/`, there are three special ones: `//` floor division (`7 // 2` gives 3), `%` remainder (`7 % 2` gives 1 — this is how you test odd and even), `**` power (`2 ** 10`).

Strings join with `+` and repeat with `*`:

```python
print(7 // 2, 7 % 2, 2 ** 10)
print("你好" + "，世界")
print("哈" * 5)
```

First, name a trap: **a string and a number can't be added directly** — `"我今年" + 15` raises an error. To join them, turn the number into text with `str()` first; the other way, use `int()` / `float()`.

Handier still is the f-string: put an `f` before the quotes, fit variables into the text with `{ }`, and types convert automatically. You'll use this one the most from now on:

**Problem:** `name` is 「小宇」 and `age` is 15. Use an f-string to print one sentence: 我叫小宇，今年15岁，明年16岁。

```python
# ✏️ 先自己试：用 f-string 拼一句话
# 提示 1：先把 name 和 age 两个变量准备好
# 提示 2：引号前加 f，变量用 { } 包住；{ } 里能写算式，比如 {age + 1}
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
name = "小宇"
age = 15
print(f"我叫{name}，今年{age}岁，明年{age + 1}岁。")
```

### Controlling decimal places in f-strings

Add `:format` after the variable name: `{value:.1f}` keeps 1 decimal place, `:.2f` keeps 2; for integers, `,` adds thousands separators. You'll need this when writing conclusions in Module 7.

**Problem:** Pi is 3.14159265. Print it rounded to 2 decimal places, then to 4. Then print the Moon's distance, 384400, with thousands separators.

```python
# ✏️ 先自己试：管住小数的样子
# 提示 1：规格跟在变量名后面的冒号后头：{pi:.2f} 是保留 2 位小数
# 提示 2：千分位逗号的规格是 , ，同样写在冒号后头
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
pi = 3.14159265
print(f"圆周率约等于 {pi:.2f}")        # 3.14
print(f"圆周率约等于 {pi:.4f}")        # 3.1416（会自动四舍五入）
distance = 384400                       # 地球到月球的平均距离（千米）
print(f"月球离我们 {distance:,} 千米")  # 384,400
```

## input: letting the program talk to you

`input("prompt")` stops and waits for you to type a line. What it gets back is always a string （字符串） — to do arithmetic, convert with `int()` first. This is the easiest thing to forget.

Run the cell below directly: in Colab an input box appears; in an environment where typing isn't possible, it automatically carries on with a default name.

```python
# input() 示例：直接运行这一格就能试
# 在 Colab 里运行后，下方会出现一个输入框，打字回车即可。
# 如果环境没法输入（比如自动运行），except 会兜底用一个默认名字，程序不会卡死。
try:
    my_name = input("请输入你的名字：")
except EOFError:
    my_name = "小宇"
print(f"你好，{my_name}！")
```

## In-class practice （课堂练习）

Do these in the lesson, with the teacher nearby (Exercises 1 to 5, about 35 minutes in total).

**Exercise 1: temperature conversion.** `F = C × 9 / 5 + 32`. Complete the code and work out what 37°C is in Fahrenheit.

```python
# ✏️ 练习 1：温度转换
# TODO：把 f = 0 里的 0 换成上面的公式（乘号写 *、除号写 /、摄氏度用变量 c），再运行
c = 37
f = 0                      # ← 改这一行
print(f"{c}°C = {f}°F")
# 检验：37°C 应该得到 98.6°F
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert abs(f - 98.6) < 0.01, f"现在算出的 f 是 {f}，还不是 98.6——检查一下公式的三部分：乘 9、除以 5、再加 32"
    print("✅ Passed — 自检通过：温度转换算对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 2: how many seconds have you lived?** Estimate from your age; count a year as 365 days. Run it once, then swap in your own numbers.

```python
# ✏️ 练习 2：你活了多少秒？
# TODO：补上 days 和 seconds 的计算（一年 365 天，一天有 24 小时、每小时 60 分钟、每分钟 60 秒）
age = 15                      # ← 换成你的年龄
days = 0                      # ← 改成「年龄 × 一年的天数」
seconds = 0                   # ← 改成「天数 × 一天的秒数」
print(f"大约活了 {seconds} 秒")
```

```python
# 🧪 自检（选做）：做完练习 2 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert days == age * 365, f"days 现在是 {days}，应该是年龄 × 365——检查练习 2 的第一处 TODO"
    assert seconds == days * 24 * 60 * 60 and seconds > 0, f"seconds 现在是 {seconds}，应该是天数 × 一天的秒数——检查练习 2 的第二处 TODO"
    print(f"✅ Passed — 自检通过：大约 {seconds:,} 秒，算对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**Exercise 3: talk to the program.** Use `input()` to ask for an age, then work out the age in 10 years. Remember: `int()` first, then calculate.

```python
# ✏️ 练习 3：和程序对话
# TODO：1) 用 input 问年龄（带 try/except 兜底，照上面示例格的写法）
#       2) 把输入转成 int
#       3) 打印 "10 年后你 __ 岁"
# 先把骨架补完整再运行：
try:
    age_text = input("请输入你的年龄：")
except EOFError:
    age_text = "15"
age_now = 0                   # ← 把 age_text 转成整数存进来
print(f"10 年后你 {0} 岁")    # ← 把 0 换成 age_now + 10
```

**Exercise 4: volume of a sphere.** The formula is `V = 4 / 3 × π × r³`. Work out the volume for radius 3; take π as 3.14159. Powers are written with `**`.

```python
# ✏️ 练习 4：球的体积
# TODO：把 volume = 0 里的 0 换成公式（r 的三次方写 r ** 3）
r = 3
pi = 3.14159
volume = 0                    # ← 改这一行
print(f"半径 {r} 的球，体积约 {volume:.2f}")
# 检验：应约为 113.10
```

```python
# 🧪 自检（选做）：做完练习 4 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert abs(volume - 113.09724) < 0.01, f"volume 现在是 {volume}，应约为 113.10——公式是 4 / 3 × π × r 的三次方，检查乘方和顺序"
    print("✅ Passed — 自检通过：球体积算对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 5: what time do you get home from a run?** You leave at 6:52 in the morning: first an easy 2 km (5 minutes per km), then a fast 3 km (4 minutes per km), then an easy 2 km again (5 minutes per km). What time do you get home, hour and minutes? Work out the total minutes first, then split it into hours and minutes with `//` and `%`. On the line that works out the total time, add a comment after it saying what that line is calculating.

```python
# ✏️ 练习 5：跑步几点到家
# TODO 1：算总用时（分钟），存进 total
# TODO 2：出发是 6 点 52 分。把 52 + total 拆成「多出的小时」和「剩下的分钟」
total = 0                     # ← 改这一行
extra_hour = 0                # ← (52 + total) 里整小时的部分，用 //
minute = 0                    # ← 剩下的分钟，用 %
print(f"到家时间：{6 + extra_hour} 点 {minute} 分")
# 检验：应得到 7 点 24 分
```

```python
# 🧪 自检（选做）：做完练习 5 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert total == 32, f"total 现在是 {total}，应是 32 分钟——三段分别算：2×5、3×4、2×5，再相加"
    assert extra_hour == 1 and minute == 24, f"到家时间现在是 {6 + extra_hour} 点 {minute} 分，应是 7 点 24 分——extra_hour 用 (52 + total) // 60，minute 用 (52 + total) % 60"
    print("✅ Passed — 自检通过：7 点 24 分到家，算对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Homework practice （课后作业）

After class, on your own. This is Lesson 1's homework: just this one challenge exercise (about 15–20 minutes; Module 0 has no separate homework, so the two modules together stay within about 30 minutes). If you are stuck for more than 10 minutes, check the hints, write down where you got stuck, and bring the question to the next lesson.

**Exercise 6 (challenge): a bookshop order.** A book's list price is 45 yuan; the bookshop buys at 40% off. Delivery: 8 yuan for the first book, then 3 yuan for each extra book. For an order of 50 books, what's the total?

```python
# ✏️ 练习 6：书店进货总价
# TODO：分别算书钱和运费，再相加
price = 45
copies = 50
books_cost = 0                # ← 每本 45 × 0.6，再乘 50 本
shipping = 0                  # ← 第一本 8 元，剩下 49 本每本 3 元
total = books_cost + shipping
print(f"订 {copies} 本，一共 {total} 元")
# 检验：应得到 1505 元
```

```python
# 🧪 自检（选做）：做完练习 6 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert abs(total - 1505) < 0.01, f"total 现在是 {total}，应是 1505 元——书钱 45 × 0.6 × 50 = 1350，运费 8 + 3 × 49 = 155，两部分分开算再对照"
    print("✅ Passed — 自检通过：总价 1505 元，算对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Common errors

- `TypeError: can only concatenate str ...`: you added a string and a number directly. Use an f-string, or `str()` first.
- `NameError: name 'xxx' is not defined`: the variable was never assigned, or the name is misspelled. Python cares about case: `Age` and `age` are two different boxes.
- Naming: letters, digits and underscores; can't start with a digit; avoid names nobody can read, like `a1b2`.

## Checklist

- [ ] A variable is a box and `=` is assignment — I can explain both
- [ ] I can name int / float / str / bool
- [ ] I can use `//`, `%`, `**`
- [ ] I can use f-strings and `:.1f`
- [ ] I know `input` gives back a string
- [ ] I finished the in-class practice (Exercises 1–5)
- [ ] I finished the homework practice (Exercise 6, about 15–20 minutes)
- [ ] (Optional) I ran the self-check cells

Next module: Module 2, conditions and loops.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

**Exercise 1**:

```python
c = 37
f = c * 9 / 5 + 32
print(f"{c}°C = {f}°F")   # 37°C = 98.6°F
```

**Exercise 2**:

```python
age = 15
days = age * 365
seconds = days * 24 * 60 * 60
print(f"大约活了 {seconds} 秒")   # 15 岁约 473,040,000 秒
```

**Exercise 3**:

```python
try:
    age_text = input("请输入你的年龄：")
except EOFError:
    age_text = "15"
age_now = int(age_text)
print(f"10 年后你 {age_now + 10} 岁")
```

Where people get stuck: if you forget the `int()` conversion, `age_text + 10` raises a `TypeError` — exactly the type error this module warned about.

**Exercise 4**:

```python
r = 3
pi = 3.14159
volume = 4 / 3 * pi * r ** 3
print(f"半径 {r} 的球，体积约 {volume:.2f}")   # 113.10
```

**Exercise 5**:

```python
total = 2 * 5 + 3 * 4 + 2 * 5          # 三段用时（分钟）相加 = 32
extra_hour = (52 + total) // 60        # 1
minute = (52 + total) % 60             # 24
print(f"到家时间：{6 + extra_hour} 点 {minute} 分")   # 7 点 24 分
```

**Exercise 6**:

```python
books_cost = 45 * 0.6 * 50             # 1350.0
shipping = 8 + 3 * 49                  # 155
total = books_cost + shipping          # 1505.0
```

</details>
