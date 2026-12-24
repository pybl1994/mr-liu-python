# Module 2: Conditions and Loops

Conditions （条件） let a program decide; loops （循环） let it repeat work. Time needed: about 1.5–2 hours.

## Lesson video

> [Video link to be replaced] `[Paste our meeting / recording link here]`. If it hasn't been sent yet, skip this cell and keep going.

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

### enumerate: carry the position along

When you want the item and its position together, use `enumerate` — it hands you both:

```python
planets = ["水星", "金星", "地球", "火星"]
for i, name in enumerate(planets):
    print(f"第 {i + 1} 颗：{name}")   # i 从 0 开始，说给人听时 +1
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

**Exercise 5: can three sides make a triangle?** The rule: every side must be shorter than the sum of the other two; if even one side fails, there's no triangle. Run it first with the given 3, 4, 9, then change c to 5 and run again.

```python
# ✏️ 练习 5：三角形判断
# TODO：把 ok = False 换成判断表达式：三条检查用 and 连起来
a = 3
b = 4
c = 9                         # ← 之后可以换成 5 再跑一次
ok = False                    # ← 改这一行
print(f"{a}、{b}、{c} 能拼成三角形吗？{ok}")
# 检验：3、4、9 应得到 False；3、4、5 应得到 True
```

```python
# 🧪 自检（选做）：做完练习 5 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert ok == ((a < b + c) and (b < a + c) and (c < a + b)), f"ok 现在是 {ok}，和三条边的检查结果对不上——每条边都要比另外两条之和短，三条检查用 and 连起来"
    print("✅ Passed — 自检通过：三角形判断正确！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 6: check Fermat's Last Theorem.** Fermat said: when n is greater than 2, aⁿ + bⁿ = cⁿ has no positive whole-number solutions. Test it with a=2, b=3, c=4, n=3: does the equation hold?

```python
# ✏️ 练习 6：费马大定理
# TODO：把 equal = False 换成判断表达式：a 的 n 次方加 b 的 n 次方，是不是等于 c 的 n 次方
a = 2
b = 3
c = 4
n = 3
equal = False                 # ← 改这一行
print(f"{a}^{n} + {b}^{n} = {a ** n + b ** n}，{c}^{n} = {c ** n}，等式成立吗？{equal}")
# 检验：35 ≠ 64，应得到 False——费马这次没说错
```

```python
# 🧪 自检（选做）：做完练习 6 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert equal == (a ** n + b ** n == c ** n), f"equal 现在是 {equal}，对不上——判断的是 a ** n + b ** n 是不是等于 c ** n"
    print("✅ Passed — 自检通过：35 ≠ 64，费马大定理这次成立！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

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
- [ ] I finished all seven exercises
- [ ] (Optional) I ran the self-check cells

Next module: Module 3, lists and dictionaries.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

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

**Exercise 7**:

```python
n = 10
while n >= 1:
    print(n)
    n = n - 1
print("发射！")
```

</details>
