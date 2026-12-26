# Module 4: Functions

Package code you use again and again into a function （函数）, give it a name, and call the name when you need it. Time needed: about 1.5 hours.

How this module is laid out: every new tool gets a small **Example** right after it is introduced — do those as you go. At the end, **In-class practice （课堂练习）** is done in the lesson, and **Homework practice （课后作业）** is about 15 minutes after class, plus one optional challenge.

## Lesson video

> 🎬 No recording for this module yet — the link will be added here after it is taught. If there is no link, skip this cell and start from the explanations below.

## What a function is

A function is like a juicer: fruit goes in (input), juice comes out (output), and you don't need to worry about how it spins inside. In code: `def` defines it and gives it a name, the brackets hold the input (the **parameters （参数）**), and when the calculation is done, `return` hands the result back.

`print()`, `len()` and `max()` are all functions other people wrote. Now it's your turn to write one.

**Problem:** Write a function `celsius_to_fahrenheit(c)`: it takes in a Celsius temperature, works out Fahrenheit with c × 9 / 5 + 32, and hands the result back. Then use it to print the conversions for 37 degrees and 100 degrees.

```python
# ✏️ 先自己试：写你的第一个函数
# 提示 1：第一行 def 函数名(参数): ，函数体缩进 4 格
# 提示 2：算出的结果用 return 交出来，不要用 print
# 提示 3：调用就是喊名字加括号：celsius_to_fahrenheit(37)
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
def celsius_to_fahrenheit(c):
    """把摄氏度换算成华氏度，交出结果。"""
    f = c * 9 / 5 + 32
    return f

print(celsius_to_fahrenheit(37))    # 98.6
print(celsius_to_fahrenheit(100))   # 212.0，水沸腾
```

Get this difference straight first: **`return` and `print` are not the same thing**. `print` shows something to a person, and then it's gone; `return` hands the result back to the program, where it can be stored in a variable and used in more calculations. Watch the contrast:

```python
def add_print(a, b):
    print(a + b)          # 只显示，不交出来

def add_return(a, b):
    return a + b          # 交出来

x = add_print(3, 4)       # 屏幕上出现了 7
print("x 是：", x)        # 但 x 是 None（什么都没有）！
y = add_return(3, 4)
print("y 是：", y)        # y 是 7，可以继续用
print("y 的两倍：", y * 2)
```

### Example: `return` hands it back, `print` only shows it

**Problem:** Write a function `double_it(n)` that **returns** twice n — no printing inside the function. Then store `double_it(21)` in a variable `saved`. If the function only prints, `saved` will hold `None` and there is nothing left to calculate with.

```python
# ✏️ Example：return 把结果交出来
# TODO 1：把 double_it 补完整：return n * 2（不要在函数里 print）
# TODO 2：把 double_it(21) 的结果存进 saved
def double_it(n):
    pass                      # ← 把 pass 换成 return 那一行
saved = None                  # ← 改这一行
print(saved)
```

```python
# 🧪 自检：做完 Example 后运行这一格
# ⏳=还没做完，❌=还差一点，✅=通过
try:
    if saved is None:
        print("⏳ Not yet — 还没完成：saved 还是 None。两种常见情况：一是 TODO 还没补完；二是 double_it 只 print 没 return——print 的函数交回来的就是 None，先检查函数里写的是不是 return。")
    else:
        assert double_it(5) == 10, f"double_it(5) 应是 10，现在得到 {double_it(5)}——函数里应是 return n * 2"
        assert saved == 42, f"saved 应是 42，现在是 {saved}——saved 存的是 double_it(21) 的结果"
        print("✅ Passed — 自检通过：return 把结果交出来了，saved 里是 42！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 Example 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认 Example 那一格能正常运行，再回来运行自检。")
```

## Default parameter values

Give a parameter a default value when you define it: if the caller doesn't pass one, the default is used; if they do, theirs is used:

```python
def greet(name, greeting="你好"):
    return f"{greeting}，{name}！"

print(greet("小宇"))                  # 用默认的"你好"
print(greet("小宇", "早上好"))        # 自己指定
```

A function can be combined with anything you've learned: package Module 2's leap-year test so any year can call it; and a function can use a loop inside:

**Problem:** First package Module 2's leap-year test as a function `is_leap(year)`. Then write a function `count_leap_years(start, end)` that counts how many leap years fall in a range of years. Print the number of leap years between 2000 and 2026.

```python
# ✏️ 先自己试：把闰年判断打包，再让它替你数数
# 提示 1：is_leap 里直接 return 那个判断表达式（规则和模块 2 一样）
# 提示 2：count 里备一个 count = 0，for 逐年问 is_leap(y)，是闰年就 count + 1
# 提示 3：数完在函数最后 return count
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
def is_leap(year):
    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

def count_leap_years(start, end):
    count = 0
    for y in range(start, end + 1):
        if is_leap(y):
            count = count + 1
    return count

print("2000 到 2026 年间有几个闰年？", count_leap_years(2000, 2026))
```

One rule to have a first impression of: a variable defined inside a function only exists inside that function (a **local variable （局部变量）**); outside, it can't be seen. The upside is that different functions can use the same variable name without colliding.

## In-class practice （课堂练习）

Do these in the lesson, with the teacher nearby (Exercises 1, 2 and 3, about 25 minutes in total).

**Exercise 1:** Write a function `circle_area(r)` that returns the area of a circle (π × r², with π = 3.14159). Complete the code and test it with r=2.

```python
# ✏️ 练习 1：圆的面积
# TODO：把 return 0 改成圆的面积公式（π 用变量 pi，半径是 r；乘方可以写 **）
def circle_area(r):
    pi = 3.14159
    return 0                  # ← 改这一行

print(circle_area(2))         # 检验：应约为 12.566
print(circle_area(5))         # 应约为 78.54
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert abs(circle_area(2) - 12.56636) < 0.01, f"circle_area(2) 现在返回 {circle_area(2)}，应约为 12.566——检查 return 后面是不是面积公式"
    assert abs(circle_area(5) - 78.53975) < 0.01, f"circle_area(5) 现在返回 {circle_area(5)}，应约为 78.54"
    print("✅ Passed — 自检通过：圆的面积函数写对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 2:** Write a function `is_prime(n)` that tests for a prime number (divisible only by 1 and itself). The idea: try dividing by everything from 2 to n-1; if one division comes out exact, it isn't prime. Then use it to find all the primes from 1 to 30.

```python
# ✏️ 练习 2：判断素数
# TODO：补全 is_prime 函数体。思路：
#   1) n < 2 时 return False
#   2) for d in range(2, n)：只要 n % d == 0 就 return False
#   3) 循环走完都没整除，return True
def is_prime(n):
    return False              # ← 把这一行换成你的实现（可以写多行）

primes = []
for n in range(1, 31):
    if is_prime(n):
        primes.append(n)
print(primes)                 # 检验：应得到 [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

```python
# 🧪 自检（选做）：做完练习 2 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert primes == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], f"primes 现在是 {primes}，应该是 1 到 30 里的全部素数——检查 is_prime 的三步：n<2、试除、循环走完才 return True"
    assert is_prime(2) and not is_prime(1) and not is_prime(9), "边界情况不对：2 是素数，1 和 9 不是——单独测一下这三个数"
    print("✅ Passed — 自检通过：素数判断写对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**Exercise 3 (challenge):** Write a function `average(numbers)` that takes a list of numbers and returns the mean. Use it on `[88, 92, 76, 95, 84]`. Hint: `sum()` and `len()`.

```python
# ✏️ 练习 3：列表平均值函数
# TODO：补全函数体：平均值 = 总和 ÷ 个数（sum 和 len 你都学过）
def average(numbers):
    return 0                  # ← 改这一行

print(average([88, 92, 76, 95, 84]))   # 检验：应得到 87.0
```

## Homework practice （课后作业）

After class, on your own (Exercises 4 and 5, about 15 minutes in total). Exercise 6 is an optional challenge （选做）. If one exercise keeps you stuck for more than 10 minutes, check the hints, write down where you got stuck, and bring the question to the next lesson.

**Exercise 4: right-justify.** Write a function `right_justify(s)`: it prints s so that its last character lands in column 30. The method: work out how many spaces to add, then stick `" " * count` on the front. Test it with `"Python"` — there should be 24 spaces in front.

```python
# ✏️ 练习 4：靠右对齐
# TODO：补全函数体：空格个数 = 30 - len(s)，再 print 拼好的字符串
def right_justify(s):
    pass                      # ← 把 pass 换成你的一行

right_justify("Python")
right_justify("astro")
# 检验：两行文字的右边缘应对齐在同一列
```

### One more idea before Exercise 5: a function can be handed over like a thing

A function name without brackets is the function itself; with brackets it means "run it now". So a function can be passed into another function as an argument （参数） — the receiving function decides when to call it. Watch:

```python
def say_hello():
    print("你好，我是函数。")

def call_it(f):
    f()          # f 是传进来的函数，这里才调用它

call_it(say_hello)   # 只写名字，不加括号：把函数本身交出去
```

**Exercise 5: let a function repeat for you.** Write `do_twice(f)`: it calls the function passed into it twice. A function can be passed into another function as an argument; when you pass one, write only its name, no brackets.

```python
# ✏️ 练习 5：重复调用
def say_hello():
    print("你好，我是函数。")

def do_twice(f):
    pass                      # ← 把 pass 换成调用 f 两次（f() 写两行）

do_twice(say_hello)           # 检验：应打印两遍「你好，我是函数。」
```

**Exercise 6 (challenge): print a grid.** Use print to build this 2×2 grid. Write one function for the horizontal-line rows and one for the vertical-line rows, then call them in the order "horizontal, vertical, horizontal, vertical, horizontal" — don't type it out line by line.

```
+---+---+
|   |   |
+---+---+
|   |   |
+---+---+
```

```python
# ✏️ 练习 6：打印网格
# TODO：补全两个函数，再按「横、竖、横、竖、横」的顺序调用它们
def print_beam():
    pass                      # ← 打印 "+---+---+"

def print_post():
    pass                      # ← 打印 "|   |   |"

# ← 在这里按顺序调用 5 次
```

## Common errors

- You get `None` back: you only `print`ed and never `return`ed, or you forgot to write `return`.
- `TypeError: ... missing 1 required positional argument`: you passed too few arguments — count them against the definition.
- Nothing happens after defining: `def` only builds the machine; it runs when you call the function name with brackets.

## Checklist

- [ ] I can define a function with `def`; parameters are the input, `return` is the output
- [ ] I can tell `print` and `return` apart
- [ ] I can give a parameter a default value
- [ ] I can hand a function to another function by its name (no brackets)
- [ ] I've used if and for inside a function
- [ ] I finished the in-class practice (Exercises 1–3)
- [ ] I finished the homework practice (Exercises 4–5; Exercise 6 optional)
- [ ] (Optional) I ran the self-check cells

Next module: Module 5, strings and the idea of files.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

**Example (return vs print)**:

```python
def double_it(n):
    return n * 2

saved = double_it(21)   # 42
```

**Exercise 1**:

```python
def circle_area(r):
    pi = 3.14159
    return pi * r * r

print(circle_area(2))   # 12.56636
print(circle_area(5))   # 78.53975
```

**Exercise 2**:

```python
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False     # 找到一个能整除的，立刻下结论
    return True

primes = []
for n in range(1, 31):
    if is_prime(n):
        primes.append(n)
print(primes)   # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

Watch where `return False` sits: **inside** the loop — the moment a divisor turns up, it hands in its answer and stops; no need to wait for the loop to finish.

**Exercise 3**:

```python
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([88, 92, 76, 95, 84]))   # 87.0
```

**Exercise 4**:

```python
def right_justify(s):
    print(" " * (30 - len(s)) + s)
```

**Exercise 5**:

```python
def do_twice(f):
    f()
    f()

do_twice(say_hello)
```

Notice that when passing a function you write only `say_hello`, no brackets — brackets mean "call it right now"; no brackets means "hand over the function itself".

**Exercise 6**:

```python
def print_beam():
    print("+---+---+")

def print_post():
    print("|   |   |")

print_beam()
print_post()
print_beam()
print_post()
print_beam()
```

</details>
