# Module 0: Getting Set Up and Your First Line of Code

No software to install — run your first line of code right in the browser. Time needed: about 1 hour.

> A welcome note from the teacher will be added here.

What to hand in after each module: see "学完一讲，交回什么" in the README. If you don't have the README, ask the teacher for it.

How this module is laid out: the main examples are **Examples** — you try first, then compare with the reference way. The exercises at the end are **In-class practice （课堂练习）**, done in the lesson.

## Lesson video

> 🎬 Lesson 1 recording (Modules 0 and 1 taught together): https://meeting.tencent.com/crm/NXpxgp1w0d
> The link expires on 2027-01-23. After that, ask the teacher for a new link.

## What Python is

A computer is very obedient and very literal: it does exactly what you tell it, but get one character wrong and it stops and asks what you mean. Programming （编程） means breaking a job into steps and writing them down with no ambiguity. Python is the language you write those steps in, and it reads close to English.

## This file is called a Notebook

Two kinds of cells: text cells hold the explanations; code cells （代码格） run when you click ▶ or press Shift + Enter, and the result appears under the cell.

Three rules: run cells from top to bottom only; if you refresh or get disconnected and things break, re-run from the first cell; before changing anything, use File → Save a copy in Drive — without a copy, your changes are gone when the page closes.

## Your first line of code

`print`: show whatever is inside the brackets. Text needs quotes — the quotes tell the computer: this is text, show it exactly as written.

**Problem:** Make the computer show one sentence: 「你好，Python！」

```python
# ✏️ 先自己试：显示一句话
# 提示：用 print 把文字显示出来；文字要加引号，电脑才知道是照原样显示
pass   # ← 把 pass 换成你的一行
```

Run yours first, then look at this way of writing it:

```python
print("你好，Python！")
print("这是我写的第一行代码。")
```

One more: put a calculation inside `print`, with no quotes, and it works it out.

```python
print(3 + 4)
print(6 * 7)
print(365 * 24)   # 一年有多少小时？
```

## Comments

A line starting with `#` is a comment （注释）: written for people to read, the computer skips it.

Do the same in your exercises: after a key line, write one short comment saying what that line is calculating. You're mostly writing it for yourself three days from now — by then you'll have forgotten too.

```python
# 下面这行在计算：一周有多少分钟
print(7 * 24 * 60)
```

## Make a mistake on purpose: reading errors

The cell below uses `try/except` to demonstrate an error （报错） safely: it tries to run, and if something goes wrong it prints the error message instead. You don't normally wrap your own code like this.

```python
try:
    print(我没有加引号)   # 故意的错误：文字没加引号，电脑不认识"我没有加引号"是什么
except Exception as e:
    print("错误类型：", type(e).__name__)
    print("错误说明：", e)
```

This time the error type is `NameError`. Real error messages can be long, but the structure is always the same: the last line gives the error type and a short explanation — **read the last line first**; above it are the line number and the line of code that failed.

The three errors beginners hit most:

| Error type | Meaning | Usual cause |
|---|---|---|
| `SyntaxError` | Grammar error | Unpaired quotes, Chinese punctuation, a missing colon |
| `NameError` | The name doesn't exist | Text without quotes, a typo, using a name before assigning it |
| `TypeError` | Wrong type | Adding text and a number directly |

When you ask for help, send three things: the code in the failing cell, the last line of the error, and what you wanted it to do.

## In-class practice （课堂练习）

All four exercises in this module are done in the lesson (Lesson 1, together with Module 1), with the teacher nearby. This module has no separate homework — Lesson 1's homework is at the end of Module 1 (Exercise 6); the two modules together come to about 30 minutes of homework.

## Try it yourself

**Exercise 1:** Change the cell below into your own: replace `___` with your name, then write one sentence you'd like to say to yourself today. Run it when you're done.

```python
# ✏️ 练习 1：改一改，再运行
print("我叫 ___，今天开始学 Python。")   # ← 把 ___ 换成你的名字
my_sentence = "___"                      # ← 把 ___ 换成一句你今天想对自己说的话
print(my_sentence)
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert my_sentence != "___" and my_sentence.strip() != "", "my_sentence 还是占位符 ___——把练习 1 里 my_sentence 的 ___ 换成你自己的一句话、运行那一格，再回来运行自检"
    print("✅ Passed — 自检通过：第一句属于你自己的代码写好了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格（把两个 ___ 都换掉），再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 1 那一格能正常运行，再回来运行自检。")
```

**Exercise 2: spot the error (no code to write).** Each of the three lines below has exactly one mistake. Guess which error each one raises, then check the reference answers at the end of the module:

1. `print("你好)` 
2. `print(年龄)` (the name 「年龄」 was never assigned a value)
3. `print("我今年" + 15)`

**Exercise 3: a better self-introduction.** Store your name in a variable first, then fit it into a sentence with an f-string (Module 1 explains f-strings properly; here just follow the pattern): replace `___` with your name and run it. When you're done, run the self-check cell right after it.

```python
# ✏️ 练习 3：自我介绍升级版
name = "___"          # ← 把 ___ 换成你的名字
print(f"你好，我是{name}，我正在学 Python！")
```

```python
# 🧪 自检（选做）：做完练习 3 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert name != "___", "name 还是 ___，先把练习 3 里的 ___ 换成你的名字、运行那一格，再回来运行自检"
    print(f"✅ Passed — 自检通过！你好，{name}，我们继续。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 3 那一格（把 ___ 换成你的名字），再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 4:** Make the computer do a sum: how many seconds are in a week? Multiplication is written `*`, and you can write the calculation straight into a variable.

```python
# ✏️ 练习 4：一星期有多少秒
# TODO：把 seconds = 0 里的 0 换成算式：一星期 7 天，一天 24 小时，后面自己接
seconds = 0                   # ← 改这一行
print("一星期有", seconds, "秒")
# 检验：应得到 604800
```

```python
# 🧪 自检（选做）：做完练习 4 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert seconds == 604800, f"seconds 现在是 {seconds}，应是 604800——一星期是 7 天，一天 24 小时、一小时 60 分钟、一分钟 60 秒，逐个乘起来"
    print("✅ Passed — 自检通过：一星期 604,800 秒，算对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Common errors

- `SyntaxError`: usually unpaired quotes, or Chinese punctuation. Quotes, brackets and commas in code must be English half-width characters.
- A big block of red text: read the last line first — the error type is there.

## Checklist

- [ ] I can say what programming and Python are
- [ ] My first code cell ran successfully
- [ ] I know: quotes for text, no quotes for calculations
- [ ] I know what's after `#` is a comment; I wrote comments on key lines in my exercises
- [ ] Exercise 1 now has my own sentence in it
- [ ] I finished the in-class practice (Exercises 1–4)
- [ ] I know Lesson 1's homework is Module 1's Exercise 6 (about 30 minutes for Modules 0 and 1 together)
- [ ] (Optional) I ran the self-check cells

Next module: Module 1, variables and data types.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

**Exercise 1**: the form is up to you, for example:

```python
print("我叫小宇，今天开始学 Python。")
print("今天天气不错，适合写代码。")
```

**Exercise 2 (spot the error)**:

1. `SyntaxError` — the quotes aren't paired (the closing quote is missing);
2. `NameError` — "年龄" was never assigned, so the computer doesn't know this name (if you meant to show the text, write `print("年龄")`);
3. `TypeError` — a string and an integer can't be added directly; use an f-string instead: `print(f"我今年{15}岁")`, or convert first: `print("我今年" + str(15) + "岁")`.

**Exercise 3**: the form is up to you, for example:

```python
name = "小宇"
print(f"你好，我是{name}，我正在学 Python！")
```

**Exercise 4**:

```python
seconds = 7 * 24 * 60 * 60
print("一星期有", seconds, "秒")   # 604800
```

</details>
