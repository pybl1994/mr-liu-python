# Module 6: First Steps with NumPy and Pandas

NumPy handles calculations on batches of numbers; Pandas handles tables with labels. In this module you'll use them to analyse a small set of exoplanet data. Time needed: about 1.5–2 hours. Both are already installed in Colab.

How this module is laid out: the main examples are **Examples** (try first, then compare); `groupby` is recognition only, with one predict-first Example. At the end, **In-class practice （课堂练习）** is done in the lesson, and **Homework practice （课后作业）** is about 15 minutes after class, plus two optional challenges.

## Lesson video

> 🎬 No recording for this module yet — the link will be added here after it is taught. If there is no link, skip this cell and start from the explanations below.

## Why change tools

Once data runs to thousands or tens of thousands of rows, hand-written loops get slow and long. Two helpers:

- **NumPy**: an "array （数组）" calculates as a whole — one command works on tens of thousands of numbers at once;
- **Pandas**: looks after tables, like Excel: rows and columns, every column with a name. Filtering, sorting and statistics all run through it.

NumPy first:

**Problem:** Turn one week of high temperatures, [21, 23, 19, 25, 22], into a NumPy array: convert the whole lot to Fahrenheit and print it; then print the mean, the highest, the lowest, and how many days went over 22 degrees.

```python
# ✏️ 先自己试：让一整排数字一起算
# 提示 1：先 import numpy as np，再用 np.array([...]) 建数组
# 提示 2：换算直接对整个数组写算式：数组 * 9 / 5 + 32
# 提示 3：超过 22 度的天数：先得到 (数组 > 22) 这一串 True/False，再 .sum() 数 True
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
import numpy as np            # 约定俗成的简写：把 numpy 请进来，起名 np

temps_c = np.array([21, 23, 19, 25, 22])   # 一周最高温（摄氏）
print(temps_c * 9 / 5 + 32)   # 整个数组一起换算成华氏，一行搞定
print("平均：", temps_c.mean())
print("最高：", temps_c.max(), " 最低：", temps_c.min())
print("超过 22 度的天数：", (temps_c > 22).sum())   # 先得到一串 True/False，再数 True 的个数
```

Look at the second line: `temps_c * 9 / 5 + 32` — a list can't be written this way. A whole row of numbers calculated at once: that's NumPy's core skill.

## Pandas: a table with names

Organise the data into a dictionary first, then turn it into a **DataFrame**: the keys are the column names, the values are that column's data. Below is teaching data on exoplanets (planets outside the Solar System); the numbers are approximations, just for practice:

```python
import pandas as pd

planets = pd.DataFrame({
    "名字": ["比邻星 b", "TRAPPIST-1e", "开普勒-186f", "开普勒-452b", "HD 40307 g", "LHS 1140 b"],
    "距离_光年": [4.2, 39.5, 582, 1400, 42, 49],
    "公转周期_天": [11.2, 6.1, 129.9, 385, 197.8, 24.7],
    "半径_地球倍": [1.1, 0.9, 1.2, 1.6, 1.5, 1.7],
})
planets
```

Learn a few of the most common moves first:

```python
print(planets.head(3))                 # 看前 3 行
print(planets.describe())              # 一键统计：每列的平均、最大、最小……
print(planets.sort_values("距离_光年"))  # 按距离从近到远排序
```

**Filtering （筛选）**: give it a condition and keep only the rows that meet it. For instance, pick out the planets with a radius under 1.5 Earths — the closer to Earth, the more worth a look:

**Problem:** Filter `planets` down to the planets with a radius under 1.5 Earth radii and print them, then print their average distance. After that, add a column 「是近邻」 to `planets`: True when the distance is under 50 light-years.

```python
# ✏️ 先自己试：筛行星，再加一列
# 提示 1：筛选句式：planets[planets["列名"] < 值]
# 提示 2：某一列的平均用 .mean()，先取出那一列再算
# 提示 3：加列就是给新列名赋值：planets["是近邻"] = planets["距离_光年"] < 50
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
small = planets[planets["半径_地球倍"] < 1.5]
print(small)
print("候选者平均距离：", small["距离_光年"].mean(), "光年")

# 还能加一列：比如"远不远"（50 光年以内算近邻）
planets["是近邻"] = planets["距离_光年"] < 50
planets
```

In Module 5 you split CSV by hand with loops and counted statistics one by one; Pandas does it in a line or two. You did it by hand first, so you know what those lines are doing behind the scenes. Tools save effort, not thinking.

## groupby: get to know its face

"Group by some label, then do statistics on each group" — for example, group by "is it a near neighbour" and compare the two groups' average distances. The tool is called **`groupby` （分组统计）**. Module 7 will use it; here, just get to know its face:

```python
# planets["是近邻"] 是上一节刚加的列（距离 < 50 光年为 True）
grouped = planets.groupby("是近邻")["距离_光年"].mean()
print(grouped)
# 读法：False 组（远处行星）的平均距离、True 组（近邻）的平均距离，一次算清
```

Just remember the sentence shape: `groupby("group by which column")["do statistics on which column"].statistic()`.

### Example: read a `groupby` line — predict first （认脸练习）

This one is recognition only — no new code to write. The `groupby` cell above grouped the planets by `是近邻` and averaged `距离_光年`. The near group is by definition all within 50 light-years; the far group is all beyond 50. **Problem:** before you scroll up to look — which group's average distance must be bigger? Store your answer in `bigger_group`: `True` for the near group, `False` for the far group. Then run the self-check.

```python
# ✏️ Example：读懂一行 groupby（先预测，再运行自检对答案）
# 预测：平均距离更大的，是近邻组（True）还是远处组（False）？
bigger_group = None   # ← 把 None 改成 True 或 False
print(bigger_group)
```

```python
# 🧪 自检：做完 Example 后运行这一格
# ⏳=还没做完，❌=还差一点，✅=通过
try:
    if bigger_group is None:
        print("⏳ Not yet — 还没完成：bigger_group 还是 None，先写下你的预测（True 或 False）。")
    else:
        assert bigger_group == False, "再想想：近邻组的行星按定义都在 50 光年以内，它们的平均距离不可能比远处组更大"
        print("✅ Passed — 自检通过：读对了——groupby 先按标签分组，再对每组算统计；远处组的平均距离更大。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行 Example 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认 Example 那一格能正常运行，再回来运行自检。")
```

## Plotting: turn data into pictures

A row of numbers doesn't show highs and lows; drawn as a picture, it's obvious at a glance. The plotting tool is called matplotlib, and there are only a few moves: bring it in with `import matplotlib.pyplot as plt`; lines with `plt.plot`, bars with `plt.bar`, scatter points with `plt.scatter`, show an image with `plt.imshow`; and finally `plt.show()` brings the picture out. Three lines put words on a picture: `plt.title` for the title, `plt.xlabel` for the horizontal axis name, `plt.ylabel` for the vertical axis name.

First, a line chart （折线图）. The data is still the 5 days of highs from before: reading numbers means comparing them one by one; drawn as a line, the rises and falls speak for themselves.

**Problem:** Join the 5 days of high temperatures into a line: the horizontal axis is Monday to Friday, with a marker on each point; the title is 「一周最高温」 and the vertical axis is 「温度 (°C)」.

```python
# ✏️ 先自己试：把气温连成折线
# 提示 1：先 import matplotlib.pyplot as plt，再写两个列表：days 是周一到周五，temps 是 [21, 23, 19, 25, 22]
# 提示 2：连线是 plt.plot(days, temps, marker="o")，marker="o" 是在每个点上标个圈
# 提示 3：标题 plt.title("一周最高温")，纵轴名 plt.ylabel("温度 (°C)")，最后 plt.show()
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
import matplotlib.pyplot as plt

# 让图里的中文正常显示（Colab 自带 Noto Sans CJK 字体）
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "WenQuanYi Zen Hei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

days = ["周一", "周二", "周三", "周四", "周五"]
temps = [21, 23, 19, 25, 22]
plt.plot(days, temps, marker="o")
plt.title("一周最高温")
plt.ylabel("温度 (°C)")
plt.show()
```

A bar chart （柱状图） compares sizes. The radii of the 6 planets in `planets` differ by only a few tenths — no feeling from the numbers alone; stand them up as bars and it's clear who is bigger without any calculating.

**Problem:** Draw the radii of the 6 planets as a bar chart: the horizontal axis is the planets' names, the bar heights are the radii (in Earth radii); the title is 「行星半径对比」 and the vertical axis is 「半径（地球倍）」.

```python
# ✏️ 先自己试：把行星半径画成柱子
# 提示 1：柱子是 plt.bar(横轴, 高度)，横轴给 planets["名字"]，高度给 planets["半径_地球倍"]
# 提示 2：名字挤在一起就加一行 plt.xticks(rotation=30)，把名字斜过来
# 提示 3：标题和纵轴名各一行，最后 plt.show()
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
plt.bar(planets["名字"], planets["半径_地球倍"])
plt.title("行星半径对比")
plt.ylabel("半径（地球倍）")
plt.xticks(rotation=30)
plt.show()
```

A scatter plot （散点图） shows relationships. Whether two quantities are related can't be seen from numbers: put one quantity on the horizontal axis and the other on the vertical, one point per set of data, and whichever way the points lean is the way the relationship goes. Try it on a week of weather: do the highs and lows rise together?

**Problem:** Draw a scatter plot: the horizontal axis is the 7 days' high temperatures, the vertical axis is each day's low; the title is 「最高温和最低温」, and the two axes are 「最高温 (°C)」 and 「最低温 (°C)」. When it's drawn, look: do the points slope up to the right, or are they a scattered mess?

```python
# ✏️ 先自己试：画散点看关系
# 数据已备好：一周 7 天的最高温和最低温（模块 7 的项目里还会再见到这组天气）
highs = [12, 13, 11, 9, 10, 12, 14]
lows = [4, 5, 3, 2, 3, 5, 6]
# 提示 1：散点是 plt.scatter(横轴, 纵轴)，横轴给 highs，纵轴给 lows
# 提示 2：标题和两个轴的名字各写一行，最后 plt.show()
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
plt.scatter(highs, lows)
plt.title("最高温和最低温")
plt.xlabel("最高温 (°C)")
plt.ylabel("最低温 (°C)")
plt.show()
```

The points walk from bottom-left to top-right: on days with higher highs, the lows are higher too. That's what it means for two quantities to be related — and that's the job a scatter plot does.

The last item: showing an image. Stored in a computer, a picture is a grid of numbers, one number per point's brightness. The picture below is a photo of a handwritten digit, shrunk to 8×8 numbers. A microscope photo of cells is the same kind of grid, just much bigger; in Module 9 you'll train a computer to recognise digits from pictures like this, and recognising cell pictures later is the same job.

Show an image with `plt.imshow(grid, cmap="gray")`: `cmap="gray"` means grayscale （灰度） — the smaller the number the blacker, the bigger the whiter; leave it out and you get false colours, which makes brightness harder to read. The axes around the picture are useless here, so turn them off with `plt.axis("off")`.

**Problem:** Show the ready-made 8×8 grid `img`: in grayscale, with the axes off. Once it's showing, look carefully: which digit does it draw?

```python
# ✏️ 先自己试：把数字方阵显示成图
# 数据已备好：img 是 8×8 的数字方阵（load_digits 是把现成数据读进来的工具，模块 9 还会再见到）
from sklearn.datasets import load_digits
digits = load_digits()
img = digits.images[0]
# 提示 1：显示图片就一行：plt.imshow(img, cmap="gray")
# 提示 2：再写一行 plt.axis("off") 关掉坐标轴，最后一行 plt.show()
pass   # ← 把 pass 换成你的代码（可以写多行）
```

Run yours first, then look at this way of writing it:

```python
plt.imshow(img, cmap="gray")
plt.axis("off")
plt.show()
print("图里的数字是：", digits.target[0])
```

## In-class practice （课堂练习）

Do these in the lesson, with the teacher nearby (Exercises 1, 2 and 3, about 25 minutes in total).

**Exercise 1:** From `planets`, filter out the planets with an orbital period under 100 days, and work out their average radius.

```python
# ✏️ 练习 1：筛选 + 平均
# TODO 1：把 fast = planets 换成筛选结果：只留「公转周期_天」小于 100 的行
#         （筛选句式照本讲前面 small 那一格的样子写）
# TODO 2：打印 fast，并打印它的平均半径（半径那一列的 .mean()）
fast = planets                # ← 改这一行
print(fast)
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert len(fast) < len(planets), "fast 还是整张表——筛选条件还没加上，看看 TODO 1"
    avg_r = fast["半径_地球倍"].mean()
    assert abs(avg_r - 1.23) < 0.05, f"筛选出的行平均半径是 {avg_r}，应约为 1.23——检查筛选条件是不是 公转周期_天 < 100"
    print("✅ Passed — 自检通过：筛选和平均都对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 1 那一格能正常运行，再回来运行自检。")
```

**Exercise 2:** Build an array with NumPy: one week of low temperatures, `[14, 15, 12, 16, 13, 15, 17]`. Work out the average low, then count how many days were below 14 degrees.

```python
# ✏️ 练习 2：NumPy 数组统计
import numpy as np
lows = np.array([14, 15, 12, 16, 13, 15, 17])
avg_low = 0        # ← 改成 lows 的平均值（数组的 .mean() 本讲用过）
cold_days = 0      # ← 改成低于 14 度的天数（提示：先得到一串 True/False，再数 True 的个数）
print("平均最低温：", avg_low)        # 检验：应约为 14.57
print("低于 14 度的天数：", cold_days)  # 检验：应为 2
```

```python
# 🧪 自检（选做）：做完练习 2 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert abs(avg_low - 14.5714) < 0.01, f"avg_low 现在是 {avg_low}，应约为 14.57——检查是不是对 lows 求了平均"
    assert cold_days == 2, f"cold_days 现在是 {cold_days}，应该是 2——检查条件是不是「低于 14」、有没有数 True 的个数"
    print("✅ Passed — 自检通过：NumPy 数组统计做对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**Exercise 3: near neighbours only.** From `planets`, filter out the planets closer than 50 light-years: how many are there? What is their average orbital period, in days?

```python
# ✏️ 练习 3：近邻行星
# TODO 1：把 near = planets 换成筛选结果：只留「距离_光年」小于 50 的行
# TODO 2：打印近邻有几颗（len），并打印它们的平均公转周期
near = planets                # ← 改这一行
print(near)
# 检验：应筛出 4 颗，平均周期约 59.95 天
```

```python
# 🧪 自检（选做）：做完练习 3 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert len(near) == 4, f"near 现在有 {len(near)} 行，应是 4 行——检查筛选条件是不是 距离_光年 < 50"
    assert abs(near['公转周期_天'].mean() - 59.95) < 0.1, f"近邻的平均公转周期现在是 {near['公转周期_天'].mean()}，应约为 59.95 天"
    print("✅ Passed — 自检通过：近邻筛对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 3 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

## Homework practice （课后作业）

After class, on your own: Exercises 4 and 6 are the must-do ones (about 15 minutes in total); Exercises 5 and 7 are optional challenges （选做）. If one exercise keeps you stuck for more than 10 minutes, check the hints, write down where you got stuck, and bring the question to the next lesson.

**Exercise 4: add a column 「周期_年」.** Orbital periods are in days right now. Add a column: the period divided by 365, turned into years; then print just the name and 周期_年 columns.

```python
# ✏️ 练习 4：加一列周期_年
# TODO 1：给 planets 加一列「周期_年」= 公转周期_天 / 365（加列的句式照本讲前面「是近邻」那一格）
# TODO 2：打印 planets 的「名字」和「周期_年」两列（打印多列的样子：planets[["名字", "周期_年"]]）
print(planets)
# 检验：比邻星 b 的周期_年应约为 0.031
```

```python
# 🧪 自检（选做）：做完练习 4 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert '周期_年' in planets.columns, f"还没有「周期_年」这一列——先完成 TODO 1"
    assert abs(planets['周期_年'].iloc[0] - 0.0307) < 0.001, f"比邻星 b 的周期_年现在是 {planets['周期_年'].iloc[0]}，应约为 0.031——检查是不是 公转周期_天 / 365"
    print("✅ Passed — 自检通过：新列加对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 5 (challenge): a whole week of temperatures in Fahrenheit.** Make one week of highs, `[12, 13, 11, 9, 10, 12, 14]`, into a NumPy array, convert the whole lot to Fahrenheit (× 9 / 5 + 32 — an array can be calculated as a whole row), then work out the Fahrenheit average.

```python
# ✏️ 练习 5：气温换华氏
import numpy as np
highs_c = np.array([12, 13, 11, 9, 10, 12, 14])
highs_f = highs_c             # ← 改成整排换算的算式
avg_f = 0                     # ← 改成 highs_f 的平均值
print("华氏气温：", highs_f)
print("平均华氏：", avg_f)
# 检验：平均应约为 52.83
```

```python
# 🧪 自检（选做）：做完练习 5 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
try:
    assert abs(avg_f - 52.83) < 0.05, f"avg_f 现在是 {avg_f}，应约为 52.83——换算公式 × 9 / 5 + 32 要对整排数组做，再求平均"
    print("✅ Passed — 自检通过：整排换算做对了！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**Exercise 6: plot a week of lows.** The data is Exercise 2's `[14, 15, 12, 16, 13, 15, 17]` again: draw it as a line chart, then work out the average low.

```python
# ✏️ 练习 6：画一周最低温的折线图
# TODO 1：把 lows 画成折线图：横轴是 1 到 7（第几天），纵轴是 lows，点上标 marker="o"
#         标题写「一周最低温」，最后 plt.show()
# TODO 2：算平均最低温，存进 avg_low 并打印（检验：约 14.57）
lows = [14, 15, 12, 16, 13, 15, 17]
avg_low = 0          # ← 改这一行
```

```python
# 🧪 自检（选做）：做完练习 6 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
# （图画没画对，自检看不出来——画完对照参考答案检查）
try:
    assert avg_low != 0, "avg_low 还是 0——TODO 2 还没做：把平均最低温算出来存进 avg_low"
    assert abs(avg_low - 14.57) < 0.05, f"平均最低温是 {avg_low}，应约为 14.57——检查 lows 的数据有没有抄错"
    print("✅ Passed — 自检通过：平均最低温算对了！图再对照一下参考答案。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 6 那一格能正常运行，再回来运行自检。")
```

**Exercise 7 (challenge): what is this picture?** A ready-made 8×8 grid of numbers, `mystery`, is a photo of some handwritten digit. Show it and look: which digit does it look like?

```python
# ✏️ 练习 7：把 mystery 显示出来，认它像哪个数字
# 数据已备好：mystery 是 8×8 的数字方阵，数越大越白
mystery = np.array([
    [ 0,  0,  0,  8, 16,  0,  0,  0],
    [ 0,  0,  8, 16, 16,  0,  0,  0],
    [ 0,  0,  0,  0, 16,  0,  0,  0],
    [ 0,  0,  0,  0, 16,  0,  0,  0],
    [ 0,  0,  0,  0, 16,  0,  0,  0],
    [ 0,  0,  0,  0, 16,  0,  0,  0],
    [ 0,  0,  0,  0, 16,  0,  0,  0],
    [ 0,  0, 16, 16, 16, 16, 16,  0],
])
# TODO 1：用 plt.imshow(mystery, cmap="gray") 显示它，再 plt.axis("off")，最后 plt.show()
# TODO 2：看清楚之后，把你认出的数字存进 guess（比如你觉得是 3，就写 guess = 3）
guess = None         # ← 改这一行
```

```python
# 🧪 自检（选做）：做完练习 7 后运行这一格，它会帮你检查对不对
# 先别读这一格的代码，运行看结果就行：⏳=还没做完，❌=还差一点，✅=通过
# （图画没画出来，自检看不出来——没看到图就先检查 TODO 1）
try:
    assert guess is not None, "guess 还没填——先把图显示出来看清楚，再把你认出的数字存进 guess"
    assert int(guess) == 1, f"你认的是 {guess}，再看一眼那张图：上头一个尖、底下一条横——是哪个数字？"
    print("✅ Passed — 自检通过：认对了，它就是 1！")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 7 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ Not quite — 还差一点：", e)
except (TypeError, ValueError):
    print("❌ Not quite — 还差一点：guess 里存数字本身，比如 guess = 1，不要带引号。")
except Exception:
    print("⏳ Not yet — 自检时遇到问题：先确认练习 7 那一格能正常运行，再回来运行自检。")
```

## Common errors

- `KeyError: '列名'`: the column name is misspelled or carries an extra space. Print `planets.columns` first and look at the real names.
- Filtering with several conditions and no brackets: bracket each condition, and join with `&`, not `and`: `(df["a"] > 1) & (df["b"] < 5)`.
- An `import` error: the fixed forms are `import numpy as np` and `import pandas as pd` — don't mistype them.
- Chinese characters in a plot turn into boxes: the Chinese font isn't set. Run the two `plt.rcParams` lines at the start of the line-chart reference first, then plot.

## Checklist

- [ ] NumPy does calculations, Pandas does tables — I know which is which
- [ ] I can calculate on a whole array at once, and use mean / max / min
- [ ] I can build a DataFrame from a dictionary and look at it
- [ ] I can filter rows, sort, and add a new column
- [ ] I've seen the groupby sentence shape, and I can read a groupby line and predict what it works out (the Example)
- [ ] I can draw a line chart, a bar chart and a scatter plot, and show an image with imshow
- [ ] I finished the in-class practice (Exercises 1–3)
- [ ] I finished the homework practice (Exercises 4 and 6; Exercises 5 and 7 optional)
- [ ] (Optional) I ran the self-check cells

The last module of the basics: Module 7, a mini project.

## Reference answers (try it yourself first, then look)

If you're stuck for 10 minutes, expand this. After reading, close it and rewrite it yourself. Copying is not practice.
<details>
<summary>Click to see the reference answers</summary>

**Example (groupby)**:

```python
bigger_group = False
```

The near group is by definition all within 50 light-years, so its average distance must be smaller than the far group's.

**Exercise 1**:

```python
fast = planets[planets["公转周期_天"] < 100]
print(fast)
print("平均半径：", fast["半径_地球倍"].mean(), "倍地球半径")   # 约 1.23
```

**Exercise 2**:

```python
import numpy as np
lows = np.array([14, 15, 12, 16, 13, 15, 17])
avg_low = lows.mean()
cold_days = (lows < 14).sum()
print("平均最低温：", avg_low)        # 约 14.57
print("低于 14 度的天数：", cold_days)  # 2 天
```

**Exercise 3**:

```python
near = planets[planets["距离_光年"] < 50]
print(len(near))                        # 4 颗
print(near["公转周期_天"].mean())       # 约 59.95 天
```

**Exercise 4**:

```python
planets["周期_年"] = planets["公转周期_天"] / 365
print(planets[["名字", "周期_年"]])
```

Dividing a whole column at once — that's where a table tool saves effort over a hand-written loop.

**Exercise 5**:

```python
highs_f = highs_c * 9 / 5 + 32
avg_f = highs_f.mean()                  # 约 52.83
```

**Exercise 6**:

```python
import matplotlib.pyplot as plt
lows = [14, 15, 12, 16, 13, 15, 17]
plt.plot([1, 2, 3, 4, 5, 6, 7], lows, marker="o")
plt.title("一周最低温")
plt.show()
avg_low = np.array(lows).mean()
print("平均最低温：", avg_low)          # 约 14.57
```

**Exercise 7**:

```python
plt.imshow(mystery, cmap="gray")
plt.axis("off")
plt.show()
guess = 1
```

Where the numbers in the grid are big, it lights up, and joined together they make a 1: a point at the top, a bar along the bottom.

</details>
