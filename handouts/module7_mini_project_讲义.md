# 模块 7：小项目，一次完整的数据探索

不学新语法。拿到数据、整理、统计、画图、写结论，独立走完一遍。预计用时：约 2 小时。

## 讲解视频

> 【视频链接待替换】`［此处粘贴我们的会议/录课链接］`。还没发就跳过这一格往下学。

## 项目背景

手头有某地连续 14 天的天气记录：日期、最高温、最低温、下没下雨。要回答四个问题：

1. 这两周整体是冷还是暖？
2. 哪天最热、哪天最冷？
3. 下雨天是不是通常更凉快？
4. 气温在升还是在降？

规矩先说：先有问题，再碰数据。

## 第一步：把数据整理成表

数据已经给你了，直接运行。比模块 6 的表多一列布尔值「下雨」。

说明一句：日期那列 `[f"12月{d}日" for d in range(9, 23)]` 是模块 3 见过的列表推导式——对 9 到 22 的每个 d 生成一个「12月d日」。一行顶一个循环。

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

weather = pd.DataFrame({
    "日期": [f"12月{d}日" for d in range(9, 23)],
    "最高温": [12, 13, 11, 9, 10, 12, 14, 15, 14, 13, 11, 10, 12, 13],
    "最低温": [4, 5, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 5],
    "下雨": [False, True, True, True, False, False, False, False, True, True, False, True, False, False],
})
weather
```

## 第二步：算统计量，回答问题 1 和 2

两个新动作，先说清：

- `weather["最高温"].idxmax()`：找出最高温最大的那行是第几号（idx 就是 index）；
- `weather.loc[位置编号]`：按编号取出那一整行。

合起来：先定位最热那天，再把那行拿出来看。`idxmin()` 同理。

```python
print("平均最高温：", weather["最高温"].mean())
print("平均最低温：", weather["最低温"].mean())
print("平均温差：", (weather["最高温"] - weather["最低温"]).mean())

hottest = weather.loc[weather["最高温"].idxmax()]
coldest = weather.loc[weather["最低温"].idxmin()]
print(f"最热的一天：{hottest['日期']}，最高温 {hottest['最高温']}°C")
print(f"最冷的一天：{coldest['日期']}，最低温 {coldest['最低温']}°C")
```

## 第三步：分组比较，回答问题 3

按「下雨 / 没下雨」分两组，分别算平均最高温。很多研究结论就是这么得出来的：

```python
rainy = weather[weather["下雨"]]
sunny = weather[~weather["下雨"]]     # ~ 表示"取反"：没下雨的那些行
print(f"下雨天共 {len(rainy)} 天，平均最高温 {rainy['最高温'].mean():.1f}°C")
print(f"晴天共 {len(sunny)} 天，平均最高温 {sunny['最高温'].mean():.1f}°C")
```

## 第四步：画图

先画折线图：横轴日期，纵轴温度，最高温、最低温各一条线：

```python
# 让图里的中文正常显示（Colab 自带 Noto Sans CJK 字体）
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "WenQuanYi Zen Hei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

plt.figure(figsize=(10, 4))
plt.plot(weather["日期"], weather["最高温"], marker="o", label="最高温")
plt.plot(weather["日期"], weather["最低温"], marker="s", label="最低温")
plt.ylabel("温度 (°C)")
plt.title("14 天气温变化")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

再画柱状图，把下雨天和晴天的平均最高温摆在一起比：

```python
plt.figure(figsize=(5, 4))
plt.bar(["下雨天", "晴天"], [rainy["最高温"].mean(), sunny["最高温"].mean()], color=["steelblue", "orange"])
plt.ylabel("平均最高温 (°C)")
plt.title("下雨天 vs 晴天")
plt.show()
```

## 第五步：写结论

统计和图表只是证据，结论得自己下。下面是模板，把空格换成你的发现。

一条规矩：结论只能说数据撑得住的话。样本只有 14 天，不能张口说「冬天总是怎样」——那叫夸大。

```python
# ✏️ 结尾练习：运行后，试着在下面这段文字里填入你的数字和判断
print("【我的结论】")
print("1. 这 14 天平均最高温约 ___ °C，整体偏 ___（冷/暖）。")
print("2. 最热的是 ___，最冷的是 ___。")
print("3. 下雨天平均最高温比晴天 ___（高/低）约 ___ °C。")
print("4. 从折线图看，两周内气温大致在 ___（上升/下降/波动）。")
print("提醒：以上结论只适用于这 14 天的数据。")
```

```python
# 🧪 自检：核对这趟探索的几个关键数字（先别读这格代码，运行看结果就行）
try:
    _ok = (
        len(weather) == 14
        and hottest["日期"] == "12月16日"
        and coldest["日期"] == "12月12日"
        and rainy["最高温"].mean() < sunny["最高温"].mean()
    )
    if _ok:
        print("✅ 自检通过：14 天数据、最热和最冷的日子、下雨天平均最高温更低，都对上了。")
    else:
        print("❌ 还差一点：有数字对不上。回头看第二步、第三步打印出来的结果，再对照最后的参考结论找差异。")
except NameError:
    print("⏳ 还没完成：先把第一步到第三步的代码格从上往下都运行一遍，再回来运行这格。")
except Exception:
    print("⏳ 还没完成：前面有格子没跑通。从第一格重新往下运行，再回来运行这格。")
```

## 走到这，全程走完了

回头看这条路：print → 变量 → 条件与循环 → 列表与字典 → 函数 → 字符串与文件 → NumPy / Pandas → 这次完整探索。

数据科学家每天的活，骨架就是这五步：**问题 → 数据 → 统计 → 图 → 结论**。真实项目无非数据更大、问题更难。

接下来往哪走，回头和老师聊：读真实 CSV 练手；多学几种图表和数据清洗；或进机器学习入门。

最后别忘了按 README 给老师反馈：哪讲卡住、哪句没看懂。说得越具体，下一版改得越准。

## 自查清单

- [ ] 五步我都独立跑完了
- [ ] （选做）运行了第五步后面的自检格，结果是 ✅
- [ ] 我会用分组比较回答「是不是」的问题
- [ ] 两张图都画出来了，能说出图里看到什么
- [ ] 四句结论是我自己写的，没有夸大
- [ ] 我记住了五步：问题 → 数据 → 统计 → 图 → 结论

全课程结束。剩下的就是自己多写。

## 参考结论（先自己写，再对照）

写完再展开。数字对不上，先回去查哪一步算错了。
<details>
<summary>点开看参考结论</summary>

1. 这 14 天平均最高温约 **12.1°C**，整体偏冷（12 月的天气，合理）；
2. 最热的是 **12月16日**（最高温 15°C），最冷的是 **12月12日**（最低温 2°C）；
3. 下雨天平均最高温约 **11.7°C**，晴天约 **12.4°C**——下雨天低约 **0.7°C**，差别不大，只能说"略低"；
4. 从折线图看，两周内气温大致在**波动**中，没有明显的持续上升或下降。

注意第 3 条的措辞：只差 0.7°C 且样本只有 14 天，所以只能说"略低"，不能下"下雨天一定更冷"的结论——这就是不夸大。

</details>
