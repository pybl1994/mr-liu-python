# Module 7: A Mini Project — One Complete Data Exploration

No new syntax. Get data, tidy it, do statistics, plot it, write conclusions — walk the whole way on your own. Time needed: about 2 hours.

## Lesson video

> 🎬 No recording for this module yet — the link will be added here after it is taught. If there is no link, skip this cell and start from the explanations below.

## Project background

You have 14 days of weather records from one place: the date, the high, the low, and whether it rained. Four questions to answer:

1. Were these two weeks cold overall, or warm?
2. Which day was hottest, and which coldest?
3. Are rainy days usually cooler?
4. Are temperatures rising or falling?

The rule first: questions before data.

## Step 1: organise the data into a table

The data is ready for you — just run it. Compared with Module 6's table, there's one extra column of booleans: 「下雨」 (rained).

One line to explain: the date column, `[f"12月{d}日" for d in range(9, 23)]`, is the list comprehension you met in Module 3 — for every d from 9 to 22 it makes one 「12月d日」. One line doing a loop's work.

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

## Step 2: statistics — answer questions 1 and 2

Two new moves, explained first:

- `weather["最高温"].idxmax()`: find which row number holds the largest high (idx is short for index);
- `weather.loc[row number]`: fetch that whole row by its number.

Together: first locate the hottest day, then pull that row out and look at it. `idxmin()` works the same way.

```python
print("平均最高温：", weather["最高温"].mean())
print("平均最低温：", weather["最低温"].mean())
print("平均温差：", (weather["最高温"] - weather["最低温"]).mean())

hottest = weather.loc[weather["最高温"].idxmax()]
coldest = weather.loc[weather["最低温"].idxmin()]
print(f"最热的一天：{hottest['日期']}，最高温 {hottest['最高温']}°C")
print(f"最冷的一天：{coldest['日期']}，最低温 {coldest['最低温']}°C")
```

## Step 3: compare groups — answer question 3

Split into two groups, "rained / didn't rain", and work out each group's average high. A lot of research conclusions are arrived at exactly this way:

```python
rainy = weather[weather["下雨"]]
sunny = weather[~weather["下雨"]]     # ~ 表示"取反"：没下雨的那些行
print(f"下雨天共 {len(rainy)} 天，平均最高温 {rainy['最高温'].mean():.1f}°C")
print(f"晴天共 {len(sunny)} 天，平均最高温 {sunny['最高温'].mean():.1f}°C")
```

## Step 4: plot it

First a line chart: dates on the horizontal axis, temperature on the vertical, one line for the highs and one for the lows:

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

Then a bar chart, putting the average highs of rainy days and sunny days side by side:

```python
plt.figure(figsize=(5, 4))
plt.bar(["下雨天", "晴天"], [rainy["最高温"].mean(), sunny["最高温"].mean()], color=["steelblue", "orange"])
plt.ylabel("平均最高温 (°C)")
plt.title("下雨天 vs 晴天")
plt.show()
```

## Step 5: write the conclusions

Statistics and charts are only evidence; the conclusions （结论） are yours to draw. Below is a template — replace the blanks with what you found.

One rule: a conclusion can only say what the data can hold up. The sample is only 14 days, so you can't open your mouth and say "winters are always…" — that's exaggerating （夸大）.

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
        print("✅ Passed — 自检通过：14 天数据、最热和最冷的日子、下雨天平均最高温更低，都对上了。")
    else:
        print("❌ Not quite — 还差一点：有数字对不上。回头看第二步、第三步打印出来的结果，再对照最后的参考结论找差异。")
except NameError:
    print("⏳ Not yet — 还没完成：先把第一步到第三步的代码格从上往下都运行一遍，再回来运行这格。")
except Exception:
    print("⏳ Not yet — 还没完成：前面有格子没跑通。从第一格重新往下运行，再回来运行这格。")
```

## That's the whole road, walked end to end

Look back along it: print → variables → conditions and loops → lists and dictionaries → functions → strings and files → NumPy / Pandas → this complete exploration.

The skeleton of a data scientist's daily work is these five steps: **question → data → statistics → chart → conclusion**. Real projects just have bigger data and harder questions.

Where to go next — talk it over with the teacher: practise on a real CSV; learn more chart types and data cleaning; or start the machine-learning introduction.

And don't forget to send the teacher feedback, as the README asks: which module got you stuck, which sentence you couldn't follow. The more specific you are, the more precisely the teacher can point you to what needs fixing.

## Optional extension （选做）— not part of the lesson

Steps 1–5 above are the in-class part of this project module — finish those first, in the lesson. The two extension exercises below are optional （选做）: same data, two more questions from a different angle, nothing new to learn. Try them only if you finish early or want more practice after class.

**Extension exercise 1: the day with the biggest temperature swing.** Add a column 「温差」 = high − low (Module 6 covered adding columns to a table), and find the day with the biggest swing.

```python
# ✏️ 扩展练习 1：温差最大的一天
# TODO 1：给 weather 加一列「温差」（最高温减最低温）
# TODO 2：照第二步的样子，用 idxmax 找出温差最大的那一行，打印日期和温差
# 检验：温差最大是 12月9日，8 度（好几天并列 8 度，idxmax 给的是第一个）
```

```python
# 🧪 自检（选做）：做完扩展练习 1 后运行这一格
try:
    if "温差" in weather.columns and weather["温差"].max() == 8:
        print("✅ Passed — 自检通过：温差列建好了，最大温差 8 度。")
    else:
        print("❌ Not quite — 还差一点：检查「温差」列是不是最高温减最低温。")
except Exception:
    print("⏳ Not yet — 还没完成：先把第一步的代码格运行一遍，再做扩展练习 1。")
```

**Extension exercise 2: first week against second week.** Cut the 14 days in half down the middle: what are the average highs of the first 7 days and the last 7 days? Which week was warmer, and by how much?

```python
# ✏️ 扩展练习 2：前后两周比
# TODO：算前 7 天和后 7 天的平均最高温（提示：weather["最高温"][:7] 取前 7 个，[7:] 取剩下的）
#       再打印两周差多少
# 检验：前一周约 11.57，后一周约 12.57——后一周暖约 1 度
```

## Checklist

- [ ] I ran all five steps on my own
- [ ] (Optional) I ran the self-check cell after Step 5 and got ✅
- [ ] I can answer an "is it true that…" question with a group comparison
- [ ] Both charts are drawn, and I can say what I see in them
- [ ] The four conclusion sentences are my own writing, with no exaggeration
- [ ] (Optional) I tried the two extension exercises
- [ ] I remember the five steps: question → data → statistics → chart → conclusion

The whole course ends here. What remains is writing more of your own.

## Reference conclusions (write yours first, then compare)

Expand this after you've written yours. If a number doesn't match, go back and check which step went wrong.
<details>
<summary>Click to see the reference conclusions</summary>

1. The average high over these 14 days is about **12.1°C** — cold overall (December weather, which makes sense);
2. The hottest day was **12月16日** (high 15°C) and the coldest was **12月12日** (low 2°C);
3. Rainy days' average high is about **11.7°C**, sunny days' about **12.4°C** — rainy days are about **0.7°C** lower. The difference is small, so all you can say is "slightly lower";
4. From the line chart, temperatures over the two weeks mostly **fluctuated**, with no clear steady rise or fall.

Watch the wording of point 3: a gap of only 0.7°C on a sample of 14 days means you can only say "slightly lower" — you can't conclude "rainy days are definitely colder". That's what not exaggerating means.

**Extension exercises**:

5. The day with the biggest temperature swing was **12月9日**, a swing of **8°C** (several days tie at 8 degrees; `idxmax` takes the first); the first 7 days' average high is about **11.6°C**, the last 7 days' about **12.6°C** — the second week warmer by about **1°C**. The size of the change is small, so the wording, again, can only be "slightly warmer".

</details>
