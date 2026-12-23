# 模块 2：条件与循环

条件让程序做决定，循环让它重复干活。预计用时：约 1.5–2 小时。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 条件：if / elif / else

水温低于 0°C 是冰，0 到 100 之间是水，都不对就是水蒸气——这类岔路用 `if` / `elif` / `else` 写。两条规矩说死：条件后加冒号 `:`；归它管的代码缩进 4 格。Python 靠缩进分清谁归谁管。

**问题：** 温度存在 temp 里：低于 0 打印「冰」，0 到 100 之间打印「液态水」，其余打印「水蒸气」。

```python
# ✏️ 先自己试：判断水是什么状态
# 提示 1：三个分支依次用 if / elif / else
# 提示 2：边界想清楚：小于 0 是冰；小于 100 是液态水；剩下的就是水蒸气
# 提示 3：条件后加冒号，归它管的 print 缩进 4 格
temp = 25
pass   # ← 把 pass 换成你的判断（可以写多行）
```

写完跑一下，再看这个写法：

```python
temp = 25
if temp < 0:
    print("冰")
elif temp < 100:
    print("液态水")
else:
    print("水蒸气")
```

把 `temp` 改成 `-5`、`100`、`230` 再跑，看输出怎么变。

比较符号：`>`、`<`、`>=`、`<=`、`==`（判断相等）、`!=`（不等于）。组合：`and` 并且、`or` 或者、`not` 取反。

新手最常犯的错：把 `==` 写成 `=`。一个判断，一个赋值。

**问题：** 分数是 86：90 以上是 A，80 以上是 B，60 以上是 C，其余是 D。把等级存进 grade，再打印出来。

```python
# ✏️ 先自己试：给分数定等级
# 提示 1：从高往低写：先 if 90 以上，再 elif 80 以上、60 以上，最后 else
# 提示 2：每个分支只给 grade 赋值，四条线比完，最后一行统一 print
score = 86
pass   # ← 把 pass 换成你的判断（可以写多行）
```

写完跑一下，再看这个写法：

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

## for 循环：对每个都做一遍

读法：「对这一串东西里的每一个，都做下面的事。」`range(5)` 给出 0, 1, 2, 3, 4——从 0 开始，到 5 之前停，含头不含尾（模块 3 还会碰到）。

```python
for i in range(5):
    print(f"这是第 {i + 1} 次举手")
```

累加：备个盒子从 0 开始，每轮往里加。下面算 1 + 2 + … + 100：

**问题：** 算 1 + 2 + … + 100，把结果打印出来。

```python
# ✏️ 先自己试：算 1 + 2 + … + 100
# 提示 1：先备一个盒子 total = 0
# 提示 2：1 到 100 是 range(1, 101)，别漏了头尾
# 提示 3：每轮把 n 加进 total：total = total + n
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
total = 0
for n in range(1, 101):      # range(1, 101) 是 1 到 100
    total = total + n        # 每轮把 n 加进 total
print(total)                 # 5050 —— 高斯小时候算的就是这道题
```

### range 的步长

`range(开始, 结束, 步长)`，步长就是每次数几个。`range(2, 21, 2)` 走的全是偶数；步长给负数，能倒着数：

```python
for n in range(2, 21, 2):        # 步长 2：只走偶数
    print(n, end=" ")
print()                          # 打印一个空行，换行

for n in range(10, 0, -1):       # 步长 -1：倒计时
    print(n, end=" ")
print()
```

### enumerate：遍历时带上编号

既想要元素又想要编号，用 `enumerate`，它把编号和元素一起给你：

```python
planets = ["水星", "金星", "地球", "火星"]
for i, name in enumerate(planets):
    print(f"第 {i + 1} 颗：{name}")   # i 从 0 开始，说给人听时 +1
```

## 调试三步

1. 先看报错最后一行，弄清是哪类错（模块 0 讲过）；
2. 缩小范围：把可疑代码注释掉一半，看错还在不在；
3. print 大法：在关键位置 `print()` 中间变量，眼见为实。

下面用第三步把累加过程打出来：

```python
total = 0
for n in range(1, 6):          # 先只算 1 到 5，方便观察
    total = total + n
    print(f"加上 {n} 之后，total = {total}")   # ← 调试用的 print，看完可以删掉
print("最终结果：", total)
```

## while 循环：条件成立就一直干

`for` 适合次数已知的重复；`while` 适合不知道几遍、只知道何时停的情况：

**问题：** 从 3 倒数：每行打印「倒计时 N」，数完最后一行打印「发射！」。

```python
# ✏️ 先自己试：倒计时
# 提示 1：while 的条件写 countdown > 0
# 提示 2：先打印，再让 countdown 减 1；忘了减，条件永远成立，就是死循环
countdown = 3
pass   # ← 把 pass 换成你的循环（可以写多行）
```

写完跑一下，再看这个写法：

```python
countdown = 3
while countdown > 0:
    print(f"倒计时 {countdown}")
    countdown = countdown - 1   # 别忘了让条件越来越接近不成立！
print("发射！")
```

先点名一个坑：忘了写 `countdown = countdown - 1`，条件永远成立，就是**死循环**，程序像卡死。碰上点代码格左边的 ■ 停止。

`break`：立刻跳出循环。`continue`：跳过这一轮，进下一轮。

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
    print(f"✅ 自检通过：{year} 年的闰年判断正确！")
except NameError:
    print("⏳ 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 2：星星三角形。** 提示：`"⭐" * i` 把星星重复 i 次。补全循环，打印 5 行，每行比上一行多一个。

```python
# ✏️ 练习 2：星星三角形
# TODO：让每行打印的星星数随 i 增加（提示：文字可以用 * 重复，模块 1 讲过）
for i in range(1, 6):
    print("⭐")               # ← 改这一行
```

**练习 3（挑战）：** 打印 1 到 20 之间所有偶数。提示：`n % 2 == 0` 就是 n 是偶数。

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
    print("✅ 自检通过：1 到 20 的偶数一个不少！")
except NameError:
    print("⏳ 还没完成：先运行练习 3 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 3 那一格能正常运行，再回来运行自检。")
```

**练习 4（挑战）：** 用负步长把 20 到 2 的偶数从大到小打印。先想清：开始、结束、步长各填什么？

```python
# ✏️ 练习 4：倒着打印偶数
# TODO：把 range(0, 0, 1) 换成正确的开始、结束、步长
for n in range(0, 0, 1):      # ← 改这一行
    print(n, end=" ")
print()
```

**练习 5：三条边能拼成三角形吗？** 规矩：任意一条边都必须比另外两条边之和短，有一条不满足就拼不成。先用给定的 3、4、9 跑，再把 c 换成 5 跑一次。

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
    print("✅ 自检通过：三角形判断正确！")
except NameError:
    print("⏳ 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 6：费马大定理验一验。** 费马说：当 n 大于 2 时，aⁿ + bⁿ = cⁿ 没有正整数解。拿 a=2、b=3、c=4、n=3 验一下：等式成立吗？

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
    print("✅ 自检通过：35 ≠ 64，费马大定理这次成立！")
except NameError:
    print("⏳ 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 7（挑战）：倒计时发射。** 用 while 把 10 到 1 一个个打印出来，最后打印「发射！」。照本讲前面 while 倒数的例子改。

```python
# ✏️ 练习 7：倒计时发射
n = 10
while n >= 1:
    # TODO 1：在下一行先打印 n，再让 n 减 1（顺序别反）
    n = n - 1
# TODO 2：循环结束后，在这里打印「发射！」（这一行不要缩进）
```

## 常见报错

- `IndentationError`：缩进没对齐。同一层级左边必须对齐。
- 条件后忘冒号：`if temp < 0` 后面必须跟 `:`。
- `=` 和 `==` 搞混：条件里永远用 `==`。

## 自查清单

- [ ] 我会写 if / elif / else，知道冒号和缩进
- [ ] 我分得清 `=` 和 `==`
- [ ] 我会 for + range 累加，会步长和 enumerate
- [ ] 我会 while，知道死循环怎么停
- [ ] 出错时我会调试三步
- [ ] 七个练习做完了
- [ ] （选做）我跑了自检格

下一讲：模块 3，列表与字典。

## 参考答案（先自己做，再看）

卡住 10 分钟再展开，看完合上，自己重写一遍。照抄等于没练。
<details>
<summary>点开看参考答案</summary>

**练习 1**：

```python
year = 2024
is_leap = (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)
print(f"{year} 年是闰年吗？{is_leap}")
```

检验：2000 → True；1900 → False（能被 100 整除但不能被 400 整除）；2024 → True。

**练习 2**：

```python
for i in range(1, 6):
    print("⭐" * i)
```

**练习 3**：

```python
evens = []
for n in range(1, 21):
    if n % 2 == 0:
        print(n)
        evens.append(n)
```

也可以用前面学过的步长写法一行搞定：`range(2, 21, 2)`。

**练习 4**：

```python
for n in range(20, 0, -2):   # 从 20 开始，步长 -2，到 0 之前停（所以最后一个是 2）
    print(n, end=" ")
print()
```

**练习 5**：

```python
ok = (a < b + c) and (b < a + c) and (c < a + b)
```

三条检查缺一不可：只查最长边也行（最长边比另两条之和短，其余两条自动满足），但三条都写更稳。

**练习 6**：

```python
equal = a ** n + b ** n == c ** n
```

2³ + 3³ = 35，4³ = 64，不相等。人类找了三百多年反例，一个都没找到，这个定理最后被证明是对的。

**练习 7**：

```python
n = 10
while n >= 1:
    print(n)
    n = n - 1
print("发射！")
```

</details>
