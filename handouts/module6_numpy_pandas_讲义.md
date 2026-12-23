# 模块 6：NumPy 与 Pandas 入门

NumPy 管成批数字的计算，Pandas 管带标签的表格。这一讲用它们分析一小份系外行星数据。预计用时：约 1.5–2 小时。Colab 里都装好了。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 为什么换工具

数据到了几千、几万行，手写循环又慢又长。两个帮手：

- **NumPy**：「数组」能整体运算，一个命令几万个数字一起算完；
- **Pandas**：管表格，像 Excel：有行有列，每列有名字。筛选、排序、统计都靠它。

先看 NumPy：

**问题：** 把一周最高温 [21, 23, 19, 25, 22] 做成 NumPy 数组：整体换算成华氏打印；再打印平均、最高、最低，和超过 22 度的天数。

```python
# ✏️ 先自己试：让一整排数字一起算
# 提示 1：先 import numpy as np，再用 np.array([...]) 建数组
# 提示 2：换算直接对整个数组写算式：数组 * 9 / 5 + 32
# 提示 3：超过 22 度的天数：先得到 (数组 > 22) 这一串 True/False，再 .sum() 数 True
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
import numpy as np            # 约定俗成的简写：把 numpy 请进来，起名 np

temps_c = np.array([21, 23, 19, 25, 22])   # 一周最高温（摄氏）
print(temps_c * 9 / 5 + 32)   # 整个数组一起换算成华氏，一行搞定
print("平均：", temps_c.mean())
print("最高：", temps_c.max(), " 最低：", temps_c.min())
print("超过 22 度的天数：", (temps_c > 22).sum())   # 先得到一串 True/False，再数 True 的个数
```

注意第二行：`temps_c * 9 / 5 + 32`，列表不能这么写。一整排数字一起算，这是 NumPy 最核心的本事。

## Pandas：一张有名字的表

数据先组织成字典，再变成 **DataFrame**：键是列名，值是这一列的数据。下面是系外行星（太阳系之外的行星）教学数据，数值是近似值，只用来练手：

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

先学几个最常用的动作：

```python
print(planets.head(3))                 # 看前 3 行
print(planets.describe())              # 一键统计：每列的平均、最大、最小……
print(planets.sort_values("距离_光年"))  # 按距离从近到远排序
```

**筛选**：给一个条件，只留下满足条件的行。比如挑半径小于 1.5 倍地球的行星——越接近地球越值得多看：

**问题：** 从 planets 里筛出半径小于 1.5 倍地球的行星，打印出来，再打印它们的平均距离；然后给 planets 加一列「是近邻」：距离小于 50 光年的记 True。

```python
# ✏️ 先自己试：筛行星，再加一列
# 提示 1：筛选句式：planets[planets["列名"] < 值]
# 提示 2：某一列的平均用 .mean()，先取出那一列再算
# 提示 3：加列就是给新列名赋值：planets["是近邻"] = planets["距离_光年"] < 50
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
small = planets[planets["半径_地球倍"] < 1.5]
print(small)
print("候选者平均距离：", small["距离_光年"].mean(), "光年")

# 还能加一列：比如"远不远"（50 光年以内算近邻）
planets["是近邻"] = planets["距离_光年"] < 50
planets
```

模块 5 手写循环拆 CSV、一个个数着统计，Pandas 一两行就办了。你先手写过，才知道这几行背后在干什么。工具是省力气的，不是省脑子的。

## groupby：先认个脸

「按某个标签分组，分别统计」——比如按「是不是近邻」分组，比两组行星的平均距离。工具叫 **`groupby`**。模块 7 要用，这里先认脸：

```python
# planets["是近邻"] 是上一节刚加的列（距离 < 50 光年为 True）
grouped = planets.groupby("是近邻")["距离_光年"].mean()
print(grouped)
# 读法：False 组（远处行星）的平均距离、True 组（近邻）的平均距离，一次算清
```

句式记住就行：`groupby("按哪列分组")["统计哪列"].统计方法()`。

## 画图：把数据变成图

一排数字看不出高低，画成图一眼就明白。画图工具叫 matplotlib，动作就几个：先 `import matplotlib.pyplot as plt` 请进来；连线用 `plt.plot`，柱子用 `plt.bar`，散点用 `plt.scatter`，显示图片用 `plt.imshow`；最后 `plt.show()` 把图亮出来。图上写字三行：`plt.title` 标题、`plt.xlabel` 横轴名、`plt.ylabel` 纵轴名。

先画折线图。数据还是前面那 5 天的最高温：看数字只能一个个比，画成线，高低起伏自己会说话。

**问题：** 把 5 天的最高温连成折线：横轴是周一到周五，每个点上标个记号；标题写「一周最高温」，纵轴写「温度 (°C)」。

```python
# ✏️ 先自己试：把气温连成折线
# 提示 1：先 import matplotlib.pyplot as plt，再写两个列表：days 是周一到周五，temps 是 [21, 23, 19, 25, 22]
# 提示 2：连线是 plt.plot(days, temps, marker="o")，marker="o" 是在每个点上标个圈
# 提示 3：标题 plt.title("一周最高温")，纵轴名 plt.ylabel("温度 (°C)")，最后 plt.show()
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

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

柱状图比大小。`planets` 里 6 颗行星的半径只差零点几，光看数字没感觉；一根根柱子立起来，谁大谁小不用算。

**问题：** 把 6 颗行星的半径画成柱状图：横轴是行星名字，柱子高度是半径（地球倍）；标题写「行星半径对比」，纵轴写「半径（地球倍）」。

```python
# ✏️ 先自己试：把行星半径画成柱子
# 提示 1：柱子是 plt.bar(横轴, 高度)，横轴给 planets["名字"]，高度给 planets["半径_地球倍"]
# 提示 2：名字挤在一起就加一行 plt.xticks(rotation=30)，把名字斜过来
# 提示 3：标题和纵轴名各一行，最后 plt.show()
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
plt.bar(planets["名字"], planets["半径_地球倍"])
plt.title("行星半径对比")
plt.ylabel("半径（地球倍）")
plt.xticks(rotation=30)
plt.show()
```

散点图看关系。两个量有没有关系，数字看不出来：一个量画横轴、一个量画纵轴，一组数据一个点，点往哪边斜，关系就往哪边走。拿一周天气试：最高温和最低温是一起涨的吗？

**问题：** 画散点图：横轴是 7 天的最高温，纵轴是当天的最低温；标题写「最高温和最低温」，两个轴分别写「最高温 (°C)」「最低温 (°C)」。画完看一眼：点往右上斜，还是乱成一团？

```python
# ✏️ 先自己试：画散点看关系
# 数据已备好：一周 7 天的最高温和最低温（模块 7 的项目里还会再见到这组天气）
highs = [12, 13, 11, 9, 10, 12, 14]
lows = [4, 5, 3, 2, 3, 5, 6]
# 提示 1：散点是 plt.scatter(横轴, 纵轴)，横轴给 highs，纵轴给 lows
# 提示 2：标题和两个轴的名字各写一行，最后 plt.show()
pass   # ← 把 pass 换成你的代码（可以写多行）
```

写完跑一下，再看这个写法：

```python
plt.scatter(highs, lows)
plt.title("最高温和最低温")
plt.xlabel("最高温 (°C)")
plt.ylabel("最低温 (°C)")
plt.show()
```

点从左下往右上走：最高温高的日子，最低温也跟着高。这就叫两个量有关系——散点图就是干这个的。

最后一件：显示图片。图片存进电脑，就是一个数字方阵，一个数管一个点的亮度。下面这张是手写数字的照片，缩成了 8×8 个数。显微镜拍的细胞照片也是这样一个方阵，只是大得多；模块 9 就要拿这样的图训练电脑认数字，以后认细胞图是同一件事。

显示图片用 `plt.imshow(方阵, cmap="gray")`：`cmap="gray"` 是灰度，数越小越黑、越大越白；不写它会变成假彩色，看亮度反而不方便。图四周的坐标轴没用，`plt.axis("off")` 关掉。

**问题：** 把备好的 8×8 方阵 `img` 显示出来：用灰度，关掉坐标轴。显示出来之后看清楚：它画的是哪个数字？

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

写完跑一下，再看这个写法：

```python
plt.imshow(img, cmap="gray")
plt.axis("off")
plt.show()
print("图里的数字是：", digits.target[0])
```

## 自己试试

**练习 1：** 从 `planets` 筛出公转周期小于 100 天的行星，算平均半径。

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
    print("✅ 自检通过：筛选和平均都对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 1 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 1 那一格能正常运行，再回来运行自检。")
```

**练习 2：** 用 NumPy 造数组：一周最低温 `[14, 15, 12, 16, 13, 15, 17]`。算平均最低温，再数几天低于 14 度。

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
    print("✅ 自检通过：NumPy 数组统计做对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 2 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 2 那一格能正常运行，再回来运行自检。")
```

**练习 3：只看近邻。** 从 `planets` 筛出距离小于 50 光年的行星：有几颗？平均公转周期是多少天？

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
    print("✅ 自检通过：近邻筛对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 3 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 4：加一列「周期_年」。** 公转周期现在是天。加一列：周期除以 365 换成年，再打印名字和周期_年两列。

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
    print("✅ 自检通过：新列加对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 4 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 5（挑战）：一整周气温换华氏。** 一周最高温 `[12, 13, 11, 9, 10, 12, 14]` 做成 NumPy 数组，整体换成华氏（× 9 / 5 + 32，数组能整排一起算），再算华氏平均。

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
    print("✅ 自检通过：整排换算做对了！")
except NameError:
    print("⏳ 还没完成：先运行练习 5 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认对应练习那一格能正常运行，再回来运行自检。")
```

**练习 6：画一周最低温。** 数据还是练习 2 的 `[14, 15, 12, 16, 13, 15, 17]`：画成折线图，再算出平均最低温。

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
    print("✅ 自检通过：平均最低温算对了！图再对照一下参考答案。")
except NameError:
    print("⏳ 还没完成：先运行练习 6 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 6 那一格能正常运行，再回来运行自检。")
```

**练习 7（挑战）：认一认这张图。** 下面备好了一个 8×8 的数字方阵 `mystery`，是某个手写数字的照片。把它显示出来，看它像哪个数字。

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
    print("✅ 自检通过：认对了，它就是 1！")
except NameError:
    print("⏳ 还没完成：先运行练习 7 那一格，再回来运行自检。")
except AssertionError as e:
    print("❌ 还差一点：", e)
except (TypeError, ValueError):
    print("❌ 还差一点：guess 里存数字本身，比如 guess = 1，不要带引号。")
except Exception:
    print("⏳ 自检时遇到问题：先确认练习 7 那一格能正常运行，再回来运行自检。")
```

## 常见报错

- `KeyError: '列名'`：列名拼错或多带空格。先 `print(planets.columns)` 看真名。
- 筛选多条件没加括号：每个条件加括号，连接用 `&` 不用 `and`：`(df["a"] > 1) & (df["b"] < 5)`。
- `import` 报错：固定写法 `import numpy as np`、`import pandas as pd`，别打错。
- 图里的中文变方框：中文字体没设上。先跑一遍折线图参考写法开头那两行 `plt.rcParams`，再画图。

## 自查清单

- [ ] NumPy 管计算、Pandas 管表格，我知道
- [ ] 我能对数组整体运算，会 mean / max / min
- [ ] 我能用字典建 DataFrame 并查看
- [ ] 我会筛选行、排序、加新列
- [ ] 我见过 groupby 的句式
- [ ] 我会画折线图、柱状图、散点图，还会用 imshow 把一张图显示出来
- [ ] 七个练习做完了
- [ ] （选做）我跑了自检格

最后一讲：模块 7，小项目。

## 参考答案（先自己做，再看）

卡住 10 分钟再展开，看完合上，自己重写一遍。照抄等于没练。
<details>
<summary>点开看参考答案</summary>

**练习 1**：

```python
fast = planets[planets["公转周期_天"] < 100]
print(fast)
print("平均半径：", fast["半径_地球倍"].mean(), "倍地球半径")   # 约 1.23
```

**练习 2**：

```python
import numpy as np
lows = np.array([14, 15, 12, 16, 13, 15, 17])
avg_low = lows.mean()
cold_days = (lows < 14).sum()
print("平均最低温：", avg_low)        # 约 14.57
print("低于 14 度的天数：", cold_days)  # 2 天
```

**练习 3**：

```python
near = planets[planets["距离_光年"] < 50]
print(len(near))                        # 4 颗
print(near["公转周期_天"].mean())       # 约 59.95 天
```

**练习 4**：

```python
planets["周期_年"] = planets["公转周期_天"] / 365
print(planets[["名字", "周期_年"]])
```

整列一起除，这就是表格工具比手写循环省事的地方。

**练习 5**：

```python
highs_f = highs_c * 9 / 5 + 32
avg_f = highs_f.mean()                  # 约 52.83
```

**练习 6**：

```python
import matplotlib.pyplot as plt
lows = [14, 15, 12, 16, 13, 15, 17]
plt.plot([1, 2, 3, 4, 5, 6, 7], lows, marker="o")
plt.title("一周最低温")
plt.show()
avg_low = np.array(lows).mean()
print("平均最低温：", avg_low)          # 约 14.57
```

**练习 7**：

```python
plt.imshow(mystery, cmap="gray")
plt.axis("off")
plt.show()
guess = 1
```

方阵里数大的地方亮出来，连起来就是一个 1：上头一个尖，底下一条横。

</details>
