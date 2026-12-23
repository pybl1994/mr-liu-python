# 模块 6：NumPy 与 Pandas 入门

NumPy 管成批数字的计算，Pandas 管带标签的表格。这一讲用它们分析一小份系外行星数据。预计用时：约 1.5–2 小时。Colab 里都装好了。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 为什么换工具

数据到了几千、几万行，手写循环又慢又长。两个帮手：

- **NumPy**：「数组」能整体运算，一个命令几万个数字一起算完；
- **Pandas**：管表格，像 Excel：有行有列，每列有名字。筛选、排序、统计都靠它。

先看 NumPy：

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

## 常见报错

- `KeyError: '列名'`：列名拼错或多带空格。先 `print(planets.columns)` 看真名。
- 筛选多条件没加括号：每个条件加括号，连接用 `&` 不用 `and`：`(df["a"] > 1) & (df["b"] < 5)`。
- `import` 报错：固定写法 `import numpy as np`、`import pandas as pd`，别打错。

## 自查清单

- [ ] NumPy 管计算、Pandas 管表格，我知道
- [ ] 我能对数组整体运算，会 mean / max / min
- [ ] 我能用字典建 DataFrame 并查看
- [ ] 我会筛选行、排序、加新列
- [ ] 我见过 groupby 的句式
- [ ] 五个练习做完了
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

</details>
