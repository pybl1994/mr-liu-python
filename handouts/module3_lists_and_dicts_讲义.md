# Module 3: Lists and Dictionaries

A list （列表） stores a row of data by position; a dictionary stores it by label. Time needed: about 1.5–2 hours.
How this module is laid out: every new tool gets a small **Example** right after it is introduced — do those as you go. At the end, **In-class practice （课堂练习）** is done in the lesson, and **Homework practice （课后作业）** is about 30 minutes after class.

## Lesson video

> 🎬 No recording for this module yet — the link will be added here after it is taught. If there is no link, skip this cell and start from the explanations below.

## Lists: a row of numbered boxes

A **list** is written inside square brackets, items separated by commas. Every box has a number (an index （索引）), and numbering **starts at 0** — the first box is 0 steps from the start, so it's 0. Most programming languages do it this way.

```python
temps = [21, 23, 19, 25, 22]     # 周一到周五的气温
print(temps[0])                  # 第一个格子：21
print(temps[2])                  # 第三个格子：19
print(temps[-1])                 # -1 是"最后一个"，很方便
print(len(temps))                # len() 数一数：一共 5 个
```

Slicing （切片）: take a short section in one go. `temps[1:3]` takes positions 1 and 2 — first included, last excluded, the same rule as `range`:

```python
temps = [21, 23, 19, 25, 22]
print(temps[1:3])     # [23, 19]
print(temps[:2])      # 从头取到编号 2 之前：[21, 23]
print(temps[3:])      # 从编号 3 取到最后：[25, 22]
```

### Example 1: indexing and slicing — predict first, then run

**Problem:** `days = ["Mon", "Tue", "Wed", "Thu", "Fri"]`. Before you run anything, guess in a comment: what is `days[0]`, what is `days[-1]`, and what does `days[1:4]` give? Then fill in the scaffold and run it to check your guesses.

```python
# ✏️ Example 1：取元素和切片（先在注释里写下你的预测，再动手）
# 我的预测：first_day 是 ___，last_day 是 ___，middle_three 是 ___
# TODO 1：把 days 的第一个元素存进 first_day（提示：编号从 0 开始）
# TODO 2：把最后一个元素存进 last_day（提示：-1 就是最后一个）
# TODO 3：把中间三个存进 middle_three（提示：切片含头不含尾）
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
first_day = None      # ← 改这一行
last_day = None       # ← 改这一行
middle_three = None   # ← 改这一行
print(first_day, last_day, middle_three)
```

```python
# 🧪 自检：做完 Example 1 后运行这一格
# ⏳=还没做完，❌=还差一点，✅=通过
try:
    if first_day is None or last_day is None or middle_three is None:
        print("⏳ Not yet — 还没完成：三个变量里还有 None，先把 Example 1 的三个 TODO 补完。")
    else:
        assert first_day == "Mon", f"first_day 现在是 {first_day}，应是 'Mon'——编号从 0 开始，第一个是 days[0]"
        assert last_day == "Fri", f"last_day 现在是 {last_day}，应是 'Fri'——最后一个用 days[-1]"
        assert middle_three == ["Tue", "Wed", "Thu"], f"middle_three 现在是 {middle_three}，应是 ['Tue', 'Wed', 'Thu']——切片 [1:4] 含头不含尾，取编号 1、2、3"
        print("✅ Passed — 自检通过：取元素和切片对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 Example 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认 Example 1 那一格能正常运行，再回来运行自检。")
```

Changing a list: replace what's in a box, `append` adds at the end, `in` asks whether something is in there:

```python
planets = ["水星", "金星", "地球"]
planets.append("火星")          # 末尾加一个
planets[0] = "Mercury"          # 把第一个格子换掉
print(planets)
print("地球" in planets)        # True，在里面
```

Three more moves: `insert` puts something at a chosen position, `remove` deletes by value, `pop` takes something out and deletes it:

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

### Example 2: changing a list — append, insert, remove, pop

**Problem:** Start with `fruits = ["apple", "banana"]`. Do four moves in order: add `"orange"` at the end; put `"grape"` at position 1; delete `"banana"` by value; take out the first item with `pop` and store it in `taken`. Predict the final list before you run.

```python
# ✏️ Example 2：改列表四招
# TODO 1：fruits.append(...) 在末尾加上 "orange"
# TODO 2：fruits.insert(1, ...) 在编号 1 处插入 "grape"，后面的往后挪
# TODO 3：fruits.remove(...) 按内容删掉 "banana"（remove 删的是值，不是编号）
# TODO 4：taken = fruits.pop(0) 取出第一个并删掉，返回值存进 taken
fruits = ["apple", "banana"]
taken = None          # ← TODO 4 里改这一行
# 在下面写 TODO 1–4 的四行代码：

print("拿走的：", taken)
print("剩下的：", fruits)
```

```python
# 🧪 自检：做完 Example 2 后运行这一格
# ⏳=还没做完，❌=还差一点，✅=通过
try:
    if taken is None:
        print("⏳ Not yet — 还没完成：taken 还是 None，先把 Example 2 的四个 TODO 补完。")
    else:
        assert taken == "apple", f"taken 现在是 {taken}，应是 'apple'——四步做完后第一个是 apple，pop(0) 取出的就是它"
        assert fruits == ["grape", "orange"], f"fruits 现在是 {fruits}，应是 ['grape', 'orange']——按 append → insert → remove → pop 的顺序一步步对"
        print("✅ Passed — 自检通过：四招都对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 Example 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认 Example 2 那一格能正常运行，再回来运行自检。")
```

### sort and sorted

Don't mix these up: `list.sort()` reorders the original list; `sorted(list)` builds a new list and leaves the original alone:

```python
scores = [88, 92, 76, 95, 84]
scores.sort()                        # sort() 直接改原列表，从小到大
print(scores)                        # [76, 84, 88, 92, 95]
print(sorted(scores, reverse=True))  # sorted() 返回新列表；reverse=True 从大到小
names = ["banana", "apple", "cherry"]
print(sorted(names))                 # 文字按字母顺序排：['apple', 'banana', 'cherry']
print(names)                         # 原列表没被动过
```

Pair a list with a `for` loop and you can process a whole row of data and work out statistics. One more to remember: `list.index(value)` tells you which box a value sits in — Exercise 1 needs it:

**Problem:** Here is a list of scores, [88, 92, 76, 95, 84]. Print the highest score, the lowest score and the average.

```python
# ✏️ 先自己试：给一排分数做统计
# 提示 1：max() 和 min() 直接对整个列表用
# 提示 2：平均分 = 总和 ÷ 个数，sum() 和 len() 你都见过
scores = [88, 92, 76, 95, 84]
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
scores = [88, 92, 76, 95, 84]
print("最高分：", max(scores))
print("最低分：", min(scores))
print("平均分：", sum(scores) / len(scores))
```

## Dictionaries: store by label

Some data is found by name: a planet has a name, a distance, an orbital period — put those in a list and you can't tell which number is which. A **dictionary （字典）** stores key → value: the key is the label, the value is the content, all inside curly brackets.

**Problem:** Store Proxima Centauri b in a dictionary `planet`: its name, its distance (4.2 light-years), its orbital period (11.2 days), and whether it's in the habitable zone (True). Print the name and the distance. Then add one more pair, 「发现年份：2016」, and finally print the whole dictionary.

```python
# ✏️ 先自己试：把一颗行星存进字典
# 提示 1：大括号里写 "键": 值，一对一对用逗号隔开
# 提示 2：取值用 planet["名字"] 这样按标签取
# 提示 3：加新的一对，就是给新键赋值：planet["发现年份"] = 2016
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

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

To walk through a dictionary, use `.items()`: `for key, value in dict.items():` hands you one pair per round. Now look at the shape of real data — "dictionaries inside a list": each row is one planet (a dictionary), and many rows line up into a table (a list):

**Problem:** A planet catalogue `catalog` is ready in the practice cell below. Print one sentence per planet: its name and how many light-years away it is.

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

Run yours first, then look at this way of writing it:

```python
catalog = [
    {"名字": "比邻星 b", "距离_光年": 4.2},
    {"名字": "TRAPPIST-1e", "距离_光年": 39.5},
    {"名字": "开普勒-186f", "距离_光年": 582},
]
for p in catalog:
    print(f"{p['名字']} 离我们 {p['距离_光年']} 光年")
```

## Nesting and `.get()`

A dictionary can hold another dictionary; to get a value, you walk in one layer at a time:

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

### Example 3: nested lookup and `.get()`

**Problem:** `student = {"名字": "小宇", "成绩": {"数学": 92, "英语": 85}}`. Get the maths score by walking in two layers. Then look up the science score with `.get(..., 0)` — science is not in there, so it should come back as 0 instead of raising an error.

```python
# ✏️ Example 3：嵌套取值和 .get()
# TODO 1：math_score 取数学成绩（提示：一层是编号/键进 "成绩"，再一层取 "数学"）
# TODO 2：science_score 用 .get("科学", 0) 取科学成绩（提示：对里层字典用 .get，键不在返回默认值）
student = {"名字": "小宇", "成绩": {"数学": 92, "英语": 85}}
math_score = None     # ← 改这一行
science_score = None  # ← 改这一行
print(math_score, science_score)
```

```python
# 🧪 自检：做完 Example 3 后运行这一格
# ⏳=还没做完，❌=还差一点，✅=通过
try:
    if math_score is None or science_score is None:
        print("⏳ Not yet — 还没完成：两个变量里还有 None，先把 Example 3 的两个 TODO 补完。")
    else:
        assert math_score == 92, f"math_score 现在是 {math_score}，应是 92——两层走：student[\"成绩\"][\"数学\"]"
        assert science_score == 0, f"science_score 现在是 {science_score}，应是 0——'科学'不在字典里，用 .get('科学', 0) 返回默认值 0，不会报错"
        print("✅ Passed — 自检通过：嵌套取值和 .get() 都对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 Example 3 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认 Example 3 那一格能正常运行，再回来运行自检。")
```

## List comprehensions (learn to read them first)

Squeezing "build a list with a loop" into one line is called a list comprehension （列表推导式）. Other people's code is full of them, so first just learn to read one. The shape: `[expression for variable in sequence]`. Module 7 uses one to generate 14 days of dates.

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

## Tuples and sets (just get familiar)

- **Tuple （元组）**: round brackets; looks like a list, but once built it can't be changed. For data that shouldn't be touched, like coordinates.
- **Set （集合）**: a bag that allows no duplicates — repeats automatically collapse to one, and checking membership is fast.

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

## In-class practice （课堂练习）

Do these in the lesson, with the teacher nearby (Exercises 1, 2 and 3, about 25 minutes in total).

**Exercise 1:** Rainfall for 7 days (in millimetres). Work out the total rainfall, and find which day was the wettest. Hint: `rain.index(max(rain))` finds the position of the largest value; numbering starts at 0, so remember to add 1 when reporting it to a person.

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
    print("✅ Passed — 自检通过：降雨统计做对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先把练习 1 的两个 TODO 补完（算出 wettest），再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 2:** Build a contacts dictionary (name → phone number; you can make the numbers up), add one more contact, then print them all with a loop.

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
    print(f"✅ Passed — 自检通过：通讯录里现在有 {len(contacts)} 位联系人！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**Exercise 3:** An observation list has duplicates in it. Use a set and `sorted()` to remove the duplicates, sort it, and print it.

```python
# ✏️ 练习 3：观测名单去重 + 排序
observed = ["火星", "金星", "火星", "木星", "金星", "土星"]
# TODO 1：先用 set(observed) 去重
# TODO 2：再用 sorted(...) 把去重结果排序，存进 uniq 并打印
uniq = observed             # ← 改这一行
print(uniq)
```

## Homework practice （课后作业）

After class, on your own — about 30 minutes in total (Exercises 4, 5 and 6). If one exercise keeps you stuck for more than 10 minutes, check the hints, write down where you got stuck, and bring the question to the next lesson.

**Exercise 4: running totals.** Turn `[1, 2, 3, 4]` into "the total up to each number": `[1, 3, 6, 10]`. Keep a `total` starting at 0; each round, add one number and store the total into a new list (the same idea as the adding-up in Module 2, except this time you keep every step's result). On each of the two lines you fill in inside the loop, write a comment saying what it's doing.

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
    print("✅ Passed — 自检通过：累计和算对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 5: take the middle section.** Remove the first and last items of a list and keep only the middle, stored in a new list. The original list must not change — use a slice, not `pop` (`pop` edits the original list directly).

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
    print("✅ Passed — 自检通过：中间段取对了，原列表没动！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 6 (challenge): count the letters.** Count how many times each letter appears in `"exoplanet"` and store the counts in a dictionary. Hint: loop over the letters and count with `.get(letter, 0) + 1` (`.get()` was covered in this module). A string can be looped over letter by letter just like a list — you saw that earlier in this module.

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
    print("✅ Passed — 自检通过：字母数对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Common errors

- `IndexError: list index out of range`: the position is past the end. Five items can only use positions 0 to 4.
- `KeyError`: the dictionary has no such key. Check the spelling first; when unsure, use `dict.get("key", default)` — it doesn't raise an error when the key is missing.
- You change one list and another changes with it: make a copy with `list(original)`; the reason comes later.

## Checklist

- [ ] Indexing starts at 0; I can fetch items, slice, and append
- [ ] I can use insert / remove / pop and sort / sorted
- [ ] I can use max / min / sum / len
- [ ] I can build a dictionary, fetch by key, and add a new key
- [ ] I've seen "dictionaries in a list", nested lookups, and `.get()`
- [ ] I can read a comprehension; I know tuples can't change and sets remove duplicates
- [ ] I finished the in-class practice (Exercises 1–3)
- [ ] I finished the homework practice (Exercises 4–6, about 30 minutes)
- [ ] (Optional) I ran the self-check cells

Next module: Module 4, functions.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

**Exercise 1**:

```python
rain = [0, 5, 12, 3, 0, 8, 20]
print("总降雨量：", sum(rain), "毫米")          # 48 毫米
wettest = rain.index(max(rain)) + 1
print(f"最湿的是第 {wettest} 天")              # 第 7 天（编号 6，显示时 +1）
```

Why the +1: `index()` gives a position counted from 0, while a person saying "day number …" counts from 1.

**Exercise 2**:

```python
contacts = {"小明": "138-0000-0001", "小红": "138-0000-0002"}
contacts["小刚"] = "138-0000-0003"
for name, phone in contacts.items():
    print(f"{name}：{phone}")
```

**Exercise 3**:

```python
uniq = sorted(set(observed))
print(uniq)   # 去重并排好序（中文按 Unicode 编码顺序排，和字典里的顺序不同，很正常）
```

`set()` does the deduplicating and `sorted()` does the sorting — two tools in relay, which is exactly the combination this module wants you to practise.

**Exercise 4**:

```python
nums = [1, 2, 3, 4]
running = []
total = 0
for n in nums:
    total = total + n          # 把这个数加进总和
    running.append(total)      # 把现在的总和记下来
print(running)   # [1, 3, 6, 10]
```

**Exercise 5**:

```python
middle = letters[1:-1]
```

A slice builds a new list and leaves the original alone. The other approach is to delete the ends directly (some textbooks call it "chop") — but that changes the original list, which this exercise forbids.

**Exercise 6**:

```python
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1
print(counts)   # {'e': 2, 'x': 1, 'o': 1, 'p': 1, 'l': 1, 'a': 1, 'n': 1, 't': 1}
```

A dictionary of "thing → count" like this has a name: a histogram （直方图）. Module 5 uses exactly this to count word frequencies.

**Example 1**:

```python
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
first_day = days[0]          # "Mon"
last_day = days[-1]          # "Fri"
middle_three = days[1:4]     # ["Tue", "Wed", "Thu"]，含头不含尾
```

**Example 2**:

```python
fruits = ["apple", "banana"]
fruits.append("orange")      # ["apple", "banana", "orange"]
fruits.insert(1, "grape")    # ["apple", "grape", "banana", "orange"]
fruits.remove("banana")      # ["apple", "grape", "orange"]
taken = fruits.pop(0)        # taken = "apple"，fruits 剩 ["grape", "orange"]
```

**Example 3**:

```python
student = {"名字": "小宇", "成绩": {"数学": 92, "英语": 85}}
math_score = student["成绩"]["数学"]        # 92，一层一层往里走
science_score = student["成绩"].get("科学", 0)   # 0，键不在也不报错
```

</details>
