# 模块 4：函数

把反复用的代码打包成函数，起个名字，喊名字就能用。预计用时：约 1.5 小时。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 函数是什么

函数像果汁机：放进水果（输入），吐出果汁（输出），内部怎么转不用管。代码里：`def` 定义并起名，括号里是输入（**参数**），算完用 `return` 交出结果。

`print()`、`len()`、`max()` 都是别人写好的函数，现在轮到你写。

**问题：** 写一个函数 celsius_to_fahrenheit(c)：收进摄氏度，按 c × 9 / 5 + 32 算出华氏度交出来；再用它打印 37 度和 100 度的换算结果。

```python
# ✏️ 先自己试：写你的第一个函数
# 提示 1：第一行 def 函数名(参数): ，函数体缩进 4 格
# 提示 2：算出的结果用 return 交出来，不要用 print
# 提示 3：调用就是喊名字加括号：celsius_to_fahrenheit(37)
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
def celsius_to_fahrenheit(c):
    """把摄氏度换算成华氏度，交出结果。"""
    f = c * 9 / 5 + 32
    return f

print(celsius_to_fahrenheit(37))    # 98.6
print(celsius_to_fahrenheit(100))   # 212.0，水沸腾
```

先说死一个区别：**`return` 和 `print` 不是一回事**。`print` 显示给人看，看完就没了；`return` 把结果交回程序，还能存进变量接着算。看对比：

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

## 参数默认值

定义参数时给默认值：调用时不传就用默认的，传了用传的：

```python
def greet(name, greeting="你好"):
    return f"{greeting}，{name}！"

print(greet("小宇"))                  # 用默认的"你好"
print(greet("小宇", "早上好"))        # 自己指定
```

函数能和学过的随便组合：把模块 2 的闰年判断打包，任何年份喊它就行；函数里也能用循环：

**问题：** 先把模块 2 的闰年判断打包成函数 is_leap(year)；再写一个函数 count_leap_years(start, end)，数一数一段年份里有几个闰年；打印 2000 到 2026 年间的闰年个数。

```python
# ✏️ 先自己试：把闰年判断打包，再让它替你数数
# 提示 1：is_leap 里直接 return 那个判断表达式（规则和模块 2 一样）
# 提示 2：count 里备一个 count = 0，for 逐年问 is_leap(y)，是闰年就 count + 1
# 提示 3：数完在函数最后 return count
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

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

一个规矩先有印象：函数里定义的变量只在函数内部有效（**局部变量**），外面看不见。好处是不同函数用同一个变量名也不打架。

## 自己试试

**练习 1：** 写函数 `circle_area(r)` 返回圆面积（π × r²，π 取 3.14159）。补全代码，用 r=2 试。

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
    print("✅ 自检通过：圆的面积函数写对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 2：** 写函数 `is_prime(n)` 判断素数（只能被 1 和它自己整除）。思路：从 2 试除到 n-1，有一次除尽就不是。再用它找出 1–30 里所有素数。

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
    print("✅ 自检通过：素数判断写对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**练习 3（挑战）：** 写函数 `average(numbers)`，收数字列表返回平均值，用它算 `[88, 92, 76, 95, 84]` 的平均分。提示：`sum()` 和 `len()`。

```python
# ✏️ 练习 3：列表平均值函数
# TODO：补全函数体：平均值 = 总和 ÷ 个数（sum 和 len 你都学过）
def average(numbers):
    return 0                  # ← 改这一行

print(average([88, 92, 76, 95, 84]))   # 检验：应得到 87.0
```

**练习 4：靠右对齐。** 写函数 `right_justify(s)`：打印 s，让它的最后一个字落在第 30 列。办法：先算要补几个空格，`" " * 个数` 拼在前面。用 `"Python"` 试，前面应有 24 个空格。

```python
# ✏️ 练习 4：靠右对齐
# TODO：补全函数体：空格个数 = 30 - len(s)，再 print 拼好的字符串
def right_justify(s):
    pass                      # ← 把 pass 换成你的一行

right_justify("Python")
right_justify("astro")
# 检验：两行文字的右边缘应对齐在同一列
```

**练习 5：让函数替你重复。** 写 `do_twice(f)`：把传进来的函数调用两次。函数也能当参数传进另一个函数，传的时候只写名字、不带括号。

```python
# ✏️ 练习 5：重复调用
def say_hello():
    print("你好，我是函数。")

def do_twice(f):
    pass                      # ← 把 pass 换成调用 f 两次（f() 写两行）

do_twice(say_hello)           # 检验：应打印两遍「你好，我是函数。」
```

**练习 6（挑战）：打印网格。** 用 print 拼出下面这个 2×2 的格子。横线行写一个函数、竖线行写一个函数，按「横、竖、横、竖、横」调用，别一行行手抄。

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

## 常见报错

- 返回 `None`：只 `print` 没 `return`，或忘了写 `return`。
- `TypeError: ... missing 1 required positional argument`：少传参数，对照定义数一数。
- 定义完没反应：`def` 只是造好机器，函数名加括号调用才跑。

## 自查清单

- [ ] 我会 def 定义函数，参数是输入、return 是输出
- [ ] 我分得清 print 和 return
- [ ] 我会给参数设默认值
- [ ] 我在函数里用过 if 和 for
- [ ] 六个练习做完了
- [ ] （选做）我跑了自检格

下一讲：模块 5，字符串与文件概念。

## 参考答案（先自己做，再看）

卡住 10 分钟再展开，看完合上，自己重写一遍。照抄等于没练。
<details>
<summary>点开看参考答案</summary>

**练习 1**：

```python
def circle_area(r):
    pi = 3.14159
    return pi * r * r

print(circle_area(2))   # 12.56636
print(circle_area(5))   # 78.53975
```

**练习 2**：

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

注意 `return False` 的位置：在循环**里面**——一发现能整除就马上交差，不用等循环跑完。

**练习 3**：

```python
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([88, 92, 76, 95, 84]))   # 87.0
```

**练习 4**：

```python
def right_justify(s):
    print(" " * (30 - len(s)) + s)
```

**练习 5**：

```python
def do_twice(f):
    f()
    f()

do_twice(say_hello)
```

注意传函数时只写 `say_hello`，不写括号——带括号是「现在就调用它」，不带括号才是「把函数本身交出去」。

**练习 6**：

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
