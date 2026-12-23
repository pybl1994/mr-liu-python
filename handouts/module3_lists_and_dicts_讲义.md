# 模块 3：列表与字典

列表按编号存一排数据，字典按标签存。预计用时：约 1.5–2 小时。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 列表：一排带编号的格子

**列表**写在方括号里，逗号隔开。每个格子有编号（索引），**从 0 开始**——第一个格子离起点 0 步，就是 0。多数编程语言都这么定。

```python
temps = [21, 23, 19, 25, 22]     # 周一到周五的气温
print(temps[0])                  # 第一个格子：21
print(temps[2])                  # 第三个格子：19
print(temps[-1])                 # -1 是"最后一个"，很方便
print(len(temps))                # len() 数一数：一共 5 个
```

切片：一次取一小段。`temps[1:3]` 取编号 1、2——含头不含尾，和 `range` 一个规矩：

```python
temps = [21, 23, 19, 25, 22]
print(temps[1:3])     # [23, 19]
print(temps[:2])      # 从头取到编号 2 之前：[21, 23]
print(temps[3:])      # 从编号 3 取到最后：[25, 22]
```

改列表：换某个格子的内容、`append` 在末尾加、`in` 问在不在里面：

```python
planets = ["水星", "金星", "地球"]
planets.append("火星")          # 末尾加一个
planets[0] = "Mercury"          # 把第一个格子换掉
print(planets)
print("地球" in planets)        # True，在里面
```

再三个动作：`insert` 插到指定位置，`remove` 按内容删，`pop` 取出来并删掉：

```python
queue = ["小明", "小红", "小刚"]
queue.insert(1, "小华")      # 在编号 1 的位置插入，后面的依次往后挪
print(queue)                 # ['小明', '小华', '小红', '小刚']
queue.remove("小红")         # 按内容删除（删掉第一个匹配的）
print(queue)                 # ['小明', '小华', '小刚']
first = queue.pop(0)         # 取出编号 0 的元素并删除，返回值就是它
print("先出来的是：", first) # 小明
print(queue)                 # ['小华', '小刚']
```

### sort 和 sorted

别搞混：`列表.sort()` 把原列表改成有序；`sorted(列表)` 生成新列表，原列表不动：

```python
scores = [88, 92, 76, 95, 84]
scores.sort()                        # sort() 直接改原列表，从小到大
print(scores)                        # [76, 84, 88, 92, 95]
print(sorted(scores, reverse=True))  # sorted() 返回新列表；reverse=True 从大到小
names = ["banana", "apple", "cherry"]
print(sorted(names))                 # 文字按字母顺序排：['apple', 'banana', 'cherry']
print(names)                         # 原列表没被动过
```

列表配 `for` 循环逐个处理，就能对一整排数据做统计。再记一个：`列表.index(值)` 告诉你某个值在第几个格子，练习 1 要用：

**问题：** 分数列表 [88, 92, 76, 95, 84]，打印最高分、最低分和平均分。

```python
# ✏️ 先自己试：给一排分数做统计
# 提示 1：max() 和 min() 直接对整个列表用
# 提示 2：平均分 = 总和 ÷ 个数，sum() 和 len() 你都见过
scores = [88, 92, 76, 95, 84]
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
scores = [88, 92, 76, 95, 84]
print("最高分：", max(scores))
print("最低分：", min(scores))
print("平均分：", sum(scores) / len(scores))
```

## 字典：按标签存

有些数据靠名字找：一颗行星有名字、距离、周期，塞进列表分不清哪个数是哪个。**字典**用键 → 值存：键是标签，值是内容，写在大括号里。

**问题：** 把比邻星 b 的名字、距离（4.2 光年）、公转周期（11.2 天）、位于宜居带（True）存进字典 planet；打印名字和距离；再加一对「发现年份：2016」，最后打印整个字典。

```python
# ✏️ 先自己试：把一颗行星存进字典
# 提示 1：大括号里写 "键": 值，一对一对用逗号隔开
# 提示 2：取值用 planet["名字"] 这样按标签取
# 提示 3：加新的一对，就是给新键赋值：planet["发现年份"] = 2016
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
planet = {
    "名字": "比邻星 b",
    "距离_光年": 4.2,
    "公转周期_天": 11.2,
    "位于宜居带": True,
}
print(planet["名字"])
print(planet["距离_光年"])
planet["发现年份"] = 2016        # 加一对新标签
print(planet)
```

遍历字典用 `.items()`：`for 键, 值 in 字典.items():`，每轮拿到一对。再看真实数据的形状——「列表里装字典」：一行是一颗行星（字典），很多行排成表（列表）：

**问题：** 下面空格里备好了一份行星目录 catalog，逐个打印一句话：每颗行星的名字 + 它离我们多少光年。

```python
# ✏️ 先自己试：逐个介绍目录里的行星
# 提示 1：for p in catalog: 一轮拿一颗行星（一整个字典）
# 提示 2：p["名字"]、p["距离_光年"] 按标签取值
# 提示 3：打印的话用 f-string 把名字和距离嵌进句子
catalog = [
    {"名字": "比邻星 b", "距离_光年": 4.2},
    {"名字": "TRAPPIST-1e", "距离_光年": 39.5},
    {"名字": "开普勒-186f", "距离_光年": 582},
]
pass   # ← 把 pass 换成你的循环（可以写多行）
```

写完跑一下，再看这个写法：

```python
catalog = [
    {"名字": "比邻星 b", "距离_光年": 4.2},
    {"名字": "TRAPPIST-1e", "距离_光年": 39.5},
    {"名字": "开普勒-186f", "距离_光年": 582},
]
for p in catalog:
    print(f"{p['名字']} 离我们 {p['距离_光年']} 光年")
```

## 嵌套和 `.get()`

字典里还能装字典，取值一层一层往里走：

```python
planet = {
    "名字": "比邻星 b",
    "基本信息": {"距离_光年": 4.2, "公转周期_天": 11.2},
}
print(planet["基本信息"]["距离_光年"])   # 先进"基本信息"，再取"距离_光年"

# 从"列表装字典"里取深层的值也一样：一层是编号，一层是键
print(catalog[0]["名字"])                # catalog 是上一格的列表

# 取值前不确定键在不在？用 .get() 更安全：在返回默认值，不在也不报错
print(planet.get("发现年份", "未知"))    # 没有这个键，返回"未知"
# 对比：planet["发现年份"] 会直接报 KeyError
```

## 列表推导式（先看懂）

把「循环生成列表」压成一行，叫列表推导式。别人的代码里到处都是，先能看懂就行。形状：`[表达式 for 变量 in 序列]`。模块 7 会用它生成 14 天的日期。

```python
# 普通写法：循环 + append
squares = []
for n in range(5):
    squares.append(n * n)
print(squares)

# 推导式写法：一行搞定，读法是"对 range(5) 里的每个 n，收集 n*n"
squares2 = [n * n for n in range(5)]
print(squares2)

# 还能带条件：只收集偶数
evens = [n for n in range(10) if n % 2 == 0]
print(evens)
```

## 元组和集合（先混个眼熟）

- **元组（tuple）**：圆括号，长得像列表，但建好不能改。装不该被动的数据，比如坐标。
- **集合（set）**：不许重复的袋子，重复的自动只剩一个，查在不在也快。

```python
point = (3, 5)               # 元组用圆括号
print(point[0], point[1])    # 取元素和列表一样
x, y = point                 # 还能一次拆给两个变量
print(x, y)
try:
    point[0] = 10            # 元组不能改：这行会报错
except TypeError as e:
    print("改元组会报 TypeError，这正是它'不能改'的证明")
```

```python
seen = ["地球", "火星", "地球", "金星", "火星"]
unique = set(seen)           # 变成集合：重复的自动去掉
print(unique)                # 顺序可能和原来不同——集合不记顺序
print(len(unique))           # 3
print("地球" in unique)      # True
```

## 自己试试

**练习 1：** 7 天的降雨量（毫米）。算总降雨量，找出最湿的是第几天。提示：`rain.index(max(rain))` 找最大值的位置；编号从 0 开始，给人看记得 +1。

```python
# ✏️ 练习 1：降雨统计
rain = [0, 5, 12, 3, 0, 8, 20]
# TODO 1：打印总降雨量（用 sum(rain)）
# TODO 2：找出最湿的一天是第几天，存进变量 wettest，再用 f-string 打印
#         提示：先用 max() 找最大降雨量，再用 .index() 找它在第几个格子；
#         编号从 0 开始，人说的「第几天」从 1 开始——想想显示时要不要 +1
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert wettest == 7, f"wettest 现在是 {wettest}，应该是 7——最湿的 20 毫米在第 7 天，想想 index() 给的编号要不要 +1"
    print("✅ 自检通过：降雨统计做对了！")
except NameError:
    print("⏳ 还没完成：先把练习 1 的两个 TODO 补完（算出 wettest），再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 2：** 建一个通讯录字典（名字 → 电话号码，号码可以编），新增一位联系人，再用循环打印全部。

```python
# ✏️ 练习 2：通讯录
contacts = {"小明": "138-0000-0001", "小红": "138-0000-0002"}
# TODO 1：再加一位联系人（照着 contacts["名字"] = "号码" 的样子写一行）
# TODO 2：用本讲讲过的 .items() 遍历，把所有联系人逐行打印出来
```

```python
# 🧪 自检（选做）：做完练习 2 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert len(contacts) >= 3, f"contacts 现在只有 {len(contacts)} 位联系人——先完成 TODO 1，再加一位"
    assert "小明" in contacts and "小红" in contacts, "原来的两位联系人不见了——新增联系人时不要把整个字典重写覆盖掉"
    print(f"✅ 自检通过：通讯录里现在有 {len(contacts)} 位联系人！")
except NameError:
    print("⏳ 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**练习 3：** 观测名单里有重复。用集合和 `sorted()` 去重、排序，打印出来。

```python
# ✏️ 练习 3：观测名单去重 + 排序
observed = ["火星", "金星", "火星", "木星", "金星", "土星"]
# TODO 1：先用 set(observed) 去重
# TODO 2：再用 sorted(...) 把去重结果排序，存进 uniq 并打印
uniq = observed             # ← 改这一行
print(uniq)
```

**练习 4：累计和。** 把 `[1, 2, 3, 4]` 变成「走到每个数为止的总和」：`[1, 3, 6, 10]`。备一个 total 从 0 开始，每轮加一个数、把 total 存进新列表（做法和模块 2 的累加一样，只是这次把每一步的结果都留下来）。 循环里补的那两行，各写一句注释，说清在干什么。

```python
# ✏️ 练习 4：累计和
nums = [1, 2, 3, 4]
running = []
total = 0
for n in nums:
    pass                      # ← 把 pass 换成两行：total 加上 n；把 total append 进 running
print(running)
# 检验：应得到 [1, 3, 6, 10]
```

```python
# 🧪 自检（选做）：做完练习 4 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert running == [1, 3, 6, 10], f"running 现在是 {running}，应是 [1, 3, 6, 10]——每轮先把 n 加进 total，再把 total 存进 running，顺序反了结果就错"
    print("✅ 自检通过：累计和算对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 5：取中间一段。** 把列表头尾各去掉一个，只留中间，存进新列表。原列表不能动——用切片，别用 pop（pop 是直接改原列表）。

```python
# ✏️ 练习 5：取中间一段
letters = ["a", "b", "c", "d", "e"]
middle = letters              # ← 改成切片：从第 2 个取到倒数第 2 个（提示：[1:-1]）
print("中间：", middle)
print("原列表：", letters)
# 检验：中间应是 ['b', 'c', 'd']，原列表还是 5 个
```

```python
# 🧪 自检（选做）：做完练习 5 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert middle == ['b', 'c', 'd'], f"middle 现在是 {middle}，应是 ['b', 'c', 'd']——切片 [1:-1] 是从编号 1 取到编号 -1 之前"
    assert len(letters) == 5, f"letters 现在只剩 {len(letters)} 个——原列表被改动了，这道题要用切片，不能用 pop"
    print("✅ 自检通过：中间段取对了，原列表没动！")
except NameError:
    print("⏳ 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 6（挑战）：数字母。** 数 `"exoplanet"` 里每个字母出现几次，存进字典。提示：循环每个字母，用 `.get(字母, 0) + 1` 计数（`.get()` 本讲讲过）。字符串能像列表一样逐个循环，本讲前面见过。

```python
# ✏️ 练习 6：数字母
word = "exoplanet"
counts = {}
for ch in word:
    pass                      # ← 把 pass 换成计数那一行（提示：counts[ch] = counts.get(ch, 0) + 1）
print(counts)
# 检验：e 应出现 2 次，其余字母各 1 次
```

```python
# 🧪 自检（选做）：做完练习 6 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert counts.get('e') == 2, f"counts 里 'e' 现在是 {counts.get('e')}，应是 2——检查计数那行是不是 counts[ch] = counts.get(ch, 0) + 1"
    assert sum(counts.values()) == 9, f"所有字母次数加起来是 {sum(counts.values())}，应是 9（exoplanet 一共 9 个字母）——是不是漏数了"
    print("✅ 自检通过：字母数对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## 常见报错

- `IndexError: list index out of range`：编号超了。5 个元素只能用 0 到 4。
- `KeyError`：字典里没这个键。先查拼写；拿不准用 `字典.get("键", 默认值)`，取不到不报错。
- 改一个列表另一个跟着变：复制一份用 `list(原列表)`，原因以后细讲。

## 自查清单

- [ ] 索引从 0 开始，我会取元素、切片、append
- [ ] 我会 insert / remove / pop、sort / sorted
- [ ] 我会 max / min / sum / len
- [ ] 我会建字典、按 key 取值、加新键
- [ ] 「列表装字典」、嵌套取值、`.get()` 我见过
- [ ] 推导式能看懂；元组不能改、集合去重，我知道
- [ ] 六个练习做完了
- [ ] （选做）我跑了自检格

下一讲：模块 4，函数。

## 参考答案（先自己做，再看）

卡住 10 分钟再展开，看完合上，自己重写一遍。照抄等于没练。
<details>
<summary>点开看参考答案</summary>

**练习 1**：

```python
rain = [0, 5, 12, 3, 0, 8, 20]
print("总降雨量：", sum(rain), "毫米")          # 48 毫米
wettest = rain.index(max(rain)) + 1
print(f"最湿的是第 {wettest} 天")              # 第 7 天（编号 6，显示时 +1）
```

为什么 +1：`index()` 给的是从 0 开始的编号，人说话的"第几天"从 1 开始。

**练习 2**：

```python
contacts = {"小明": "138-0000-0001", "小红": "138-0000-0002"}
contacts["小刚"] = "138-0000-0003"
for name, phone in contacts.items():
    print(f"{name}：{phone}")
```

**练习 3**：

```python
uniq = sorted(set(observed))
print(uniq)   # 去重并排好序（中文按 Unicode 编码顺序排，和字典里的顺序不同，很正常）
```

`set()` 负责去重，`sorted()` 负责排序——两个工具接力，正是这一讲想让你练的组合。

**练习 4**：

```python
nums = [1, 2, 3, 4]
running = []
total = 0
for n in nums:
    total = total + n          # 把这个数加进总和
    running.append(total)      # 把现在的总和记下来
print(running)   # [1, 3, 6, 10]
```

**练习 5**：

```python
middle = letters[1:-1]
```

切片生成一个新列表，原列表不动。另一种做法是把头尾直接删掉（有些教材叫 chop）——那样原列表就变了，这道题不要。

**练习 6**：

```python
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1
print(counts)   # {'e': 2, 'x': 1, 'o': 1, 'p': 1, 'l': 1, 'a': 1, 'n': 1, 't': 1}
```

这种「东西 → 次数」的字典有个名字，叫直方图。模块 5 数词频用的就是它。

</details>
