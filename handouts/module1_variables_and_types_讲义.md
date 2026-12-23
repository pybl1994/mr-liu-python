# 模块 1：变量与数据类型

变量存数据，类型决定数据能干什么。预计用时：约 1–1.5 小时。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 变量是什么

变量是贴了标签的盒子：`age = 15` 是把 15 放进标签为 `age` 的盒子。这里的 `=` 是赋值——把右边放进左边，不是数学里的相等。以后写 `age`，电脑就取出 15 来用。

```python
name = "小宇"      # 盒子里放文字
age = 15           # 盒子里放整数
print(name)
print(age)
print(age + 1)     # 取出 15，加 1
```

盒子里的东西随时能换：

```python
score = 80
print(score)
score = 95        # 把新值放进去，旧值就被替换了
print(score)
```

## 四种最常见的数据类型

| 类型 | 英文 | 样子 | 装什么 |
|---|---|---|---|
| 整数 | `int` | `15`、`-3` | 计数、年龄 |
| 小数 | `float` | `3.14`、`-0.5` | 测量值、价格 |
| 字符串 | `str` | `"你好"`、`'abc'` | 文字（要引号） |
| 布尔值 | `bool` | `True`、`False` | 是 / 否 |

查类型用 `type()`：

```python
print(type(15))
print(type(3.14))
print(type("你好"))
print(type(True))
```

## 运算的规矩

`+`、`-`、`*`、`/` 之外，三个特别的：`//` 整除（`7 // 2` 得 3）、`%` 取余（`7 % 2` 得 1，判奇偶靠它）、`**` 乘方（`2 ** 10`）。

字符串用 `+` 拼接、用 `*` 重复：

```python
print(7 // 2, 7 % 2, 2 ** 10)
print("你好" + "，世界")
print("哈" * 5)
```

先点名一个坑：**字符串和数字不能直接相加**，`"我今年" + 15` 会报错。想拼，先 `str()` 把数字转成文字；反过来用 `int()` / `float()`。

更顺手的是 f-string：引号前加 `f`，变量用 `{ }` 嵌进文字，类型自动转。以后最常用它：

```python
name = "小宇"
age = 15
print(f"我叫{name}，今年{age}岁，明年{age + 1}岁。")
```

### f-string 管小数位数

变量名后加 `:规格`：`{值:.1f}` 保留 1 位小数，`:.2f` 是 2 位；整数加 `,` 带千分位逗号。模块 7 写结论要用。

```python
pi = 3.14159265
print(f"圆周率约等于 {pi:.2f}")        # 3.14
print(f"圆周率约等于 {pi:.4f}")        # 3.1416（会自动四舍五入）
distance = 384400                       # 地球到月球的平均距离（千米）
print(f"月球离我们 {distance:,} 千米")  # 384,400
```

## input：让程序跟你说话

`input("提示")` 停住等你敲一行字。它拿到的永远是字符串，要算数先 `int()` 转——这点最容易忘。

下面这格直接运行：Colab 里会出输入框；没法输入的环境会自动用默认名字往下走。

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

## 自己试试

**练习 1：温度转换。** `F = C × 9 / 5 + 32`。补全代码，算 37°C 是多少华氏度。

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
    print("✅ 自检通过：温度转换算对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 2：你活了多少秒？** 拿你的年龄估算，一年按 365 天。先跑一遍，再换成你自己的数字。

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
    print(f"✅ 自检通过：大约 {seconds:,} 秒，算对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**练习 3：和程序对话。** 用 `input()` 问年龄，算出 10 年后的年龄。记住：先 `int()` 再算。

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

**练习 4：球的体积。** 球体积公式 `V = 4 / 3 × π × r³`。算半径 3 的球体积，π 取 3.14159。乘方用 `**`。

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
    print("✅ 自检通过：球体积算对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 5：跑步几点到家。** 早上 6:52 出门跑步：先慢跑 2 公里（每公里 5 分钟），再快跑 3 公里（每公里 4 分钟），最后慢跑 2 公里（每公里 5 分钟）。算几点几分到家。先算总分钟数，再用 `//` 和 `%` 拆成小时和分钟。 算总用时那一行，后面写一句注释，说清这行在算什么。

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
    print("✅ 自检通过：7 点 24 分到家，算对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 6（挑战）：书店进货算总价。** 一本书定价 45 元，书店进货打六折；运费：第一本 8 元，之后每本 3 元。订 50 本，一共多少钱？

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
    print("✅ 自检通过：总价 1505 元，算对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## 常见报错

- `TypeError: can only concatenate str ...`：字符串和数字直接相加了。用 f-string，或先 `str()`。
- `NameError: name 'xxx' is not defined`：变量没赋值，或名字拼错。Python 分大小写，`Age` 和 `age` 是两个盒子。
- 起名：字母、数字、下划线，不能数字开头；别用 `a1b2` 这种看不懂的。

## 自查清单

- [ ] 变量是盒子、`=` 是赋值，我能说清
- [ ] int / float / str / bool 我能说出
- [ ] 我会用 `//`、`%`、`**`
- [ ] 我会用 f-string 和 `:.1f`
- [ ] input 拿到的是字符串，我知道
- [ ] 六个练习做完了
- [ ] （选做）我跑了自检格

下一讲：模块 2，条件与循环。

## 参考答案（先自己做，再看）

卡住 10 分钟再展开，看完合上，自己重写一遍。照抄等于没练。
<details>
<summary>点开看参考答案</summary>

**练习 1**：

```python
c = 37
f = c * 9 / 5 + 32
print(f"{c}°C = {f}°F")   # 37°C = 98.6°F
```

**练习 2**：

```python
age = 15
days = age * 365
seconds = days * 24 * 60 * 60
print(f"大约活了 {seconds} 秒")   # 15 岁约 473,040,000 秒
```

**练习 3**：

```python
try:
    age_text = input("请输入你的年龄：")
except EOFError:
    age_text = "15"
age_now = int(age_text)
print(f"10 年后你 {age_now + 10} 岁")
```

卡点提示：忘了 `int()` 转换时，`age_text + 10` 会报 `TypeError`——这正是本讲贴士里说的类型错误。

**练习 4**：

```python
r = 3
pi = 3.14159
volume = 4 / 3 * pi * r ** 3
print(f"半径 {r} 的球，体积约 {volume:.2f}")   # 113.10
```

**练习 5**：

```python
total = 2 * 5 + 3 * 4 + 2 * 5          # 三段用时（分钟）相加 = 32
extra_hour = (52 + total) // 60        # 1
minute = (52 + total) % 60             # 24
print(f"到家时间：{6 + extra_hour} 点 {minute} 分")   # 7 点 24 分
```

**练习 6**：

```python
books_cost = 45 * 0.6 * 50             # 1350.0
shipping = 8 + 3 * 49                  # 155
total = books_cost + shipping          # 1505.0
```

</details>
