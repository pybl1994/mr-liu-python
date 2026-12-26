# Module 9: First Steps in Deep Learning

The teacher leads this module. Deep learning （深度学习） is one kind of machine learning; the model it uses is called a neural network （神经网络）.

Yesterday's method needed a person to decide in advance which numbers to measure. Today's is different: hand it the whole picture, and it learns how to look by itself.

How this module is laid out: a demonstration lesson like Module 8 — all four exercises are **In-class practice （课堂练习）**, done in the lesson (Exercises 3 and 4 come after the rules sections below). There is no required homework; one optional item sits before the checklist.

## Look at the data first

We'll use a ready-made dataset of handwritten digits: 1797 small pictures, each 8×8 pixels, of the digits 0 to 9 written by a person.

```python
# 工具箱代码：把数据读进来
# 这一格不用改，运行就行
from sklearn.datasets import load_digits
import numpy as np

digits = load_digits()
X = digits.data / 16.0        # 像素原来是 0 到 16，先除以 16 压到 0 到 1，神经网络习惯吃这种数
y = digits.target             # 每张图的答案：是哪个数字
print("一共", len(X), "张图，每张图", X.shape[1], "个像素")
```

Draw the first picture out and look at it:

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(3, 3))
plt.imshow(digits.images[0], cmap="gray")
plt.title(f"label: {y[0]}")
plt.axis("off")
plt.show()
print("这张图的答案是：", y[0])
```

```python
# 一次看 10 张，感受一下手写数字写得有多不一样
plt.figure(figsize=(8, 3))
for i in range(10):
    plt.subplot(2, 5, i + 1)
    plt.imshow(digits.images[i], cmap="gray")
    plt.title(str(y[i]))
    plt.axis("off")
plt.tight_layout()
plt.show()
```

The same digit, written differently by everyone. Getting a computer to recognise this is harder than yesterday's flowers.

## The rule is still the same one

Training set and test set stay separate. And there's a new one: a neural network trains by adjusting slowly, and `max_iter` is the most rounds of adjusting it gets — too few rounds and it hasn't finished learning.

```python
# 工具箱代码：分堆、训练一个小神经网络、考试
# hidden_layer_sizes=(32,) 的意思是中间层放 32 个神经元，这个数练习里要改
import warnings
warnings.filterwarnings("ignore")     # 训练时有一句提醒，先关掉，不影响结果

from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=400, random_state=1)
net = MLPClassifier(hidden_layer_sizes=(32,), max_iter=300, random_state=1)
net.fit(X_train, y_train)
answers = net.predict(X_test)
acc = accuracy_score(y_test, answers)
print("准确率：", acc)
```

Look at where it goes wrong. Pick out the pictures it got wrong, labelled with the answer and its guess:

```python
# 工具箱代码：挑出认错的图
wrong = [i for i in range(len(y_test)) if answers[i] != y_test[i]]
print("400 张考试题，错了", len(wrong), "张")
plt.figure(figsize=(8, 2.5))
for j, i in enumerate(wrong[:5]):
    plt.subplot(1, 5, j + 1)
    plt.imshow(X_test[i].reshape(8, 8), cmap="gray")
    plt.title(f"true {y_test[i]}, guess {answers[i]}")
    plt.axis("off")
plt.tight_layout()
plt.show()
```

The pictures it got wrong are mostly untidily written, or shaped like another digit — the kind a person would hesitate over too.

## In-class practice （课堂练习）— follow along in the lesson （课上跟着做）

**Exercise 1:** Change the number of neurons （神经元） in the middle layer and watch how the accuracy changes.

```python
# ✏️ 练习 1：改神经元个数
# 把 neurons 改成别的数，比如 8 或 100，再运行整格（训练要等几秒）
neurons = 32          # ← 改这个数
net2 = MLPClassifier(hidden_layer_sizes=(neurons,), max_iter=300, random_state=1)
net2.fit(X_train, y_train)
acc2 = accuracy_score(y_test, net2.predict(X_test))
print("神经元", neurons, "个，准确率：", acc2)
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格
try:
    if neurons == 32:
        print("⏳ Not yet — 还没完成：先把练习 1 里的 neurons 改成别的数（比如 8 或 100），运行那一格，再回来。")
    elif 0.7 <= acc2 <= 1.0:
        print(f"✅ Passed — 自检通过：神经元改成 {neurons} 个，准确率是 {acc2}。")
        print("和 32 个时比一比：个数不是越多越准，多了还训得慢。")
    else:
        print(f"❌ Not quite — 还差一点：准确率是 {acc2}，低得不正常。检查 neurons 是不是改成了 4 到 200 之间的整数。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格，再回来运行自检。")
```

**Exercise 2:** Pick a test picture yourself, let the model guess, and you be the judge.

```python
# ✏️ 练习 2：挑一张图考它
# 把 which 改成 0 到 399 之间的一个数，运行后先看图，再看它猜得对不对
which = 0          # ← 改这个数
plt.figure(figsize=(3, 3))
plt.imshow(X_test[which].reshape(8, 8), cmap="gray")
plt.axis("off")
plt.show()
print("模型猜：", net.predict([X_test[which]])[0])
print("正确答案：", y_test[which])
```

## The rules to remember from today

A neural network is not "the more neurons the better", and not "the longer it trains the better" either. When you turn a parameter up, first check whether the accuracy went up, then check how much extra time it cost.

The models on a phone that recognise faces and handwriting are the same thing as today's — just with much bigger pictures, many more layers and far more data.

**Exercise 3:** Turn the middle layer from one layer into two. `(32, 16)` means: a first layer of 32 neurons, then another layer of 16. Train one and see how its accuracy compares with one layer of 32.

```python
# ✏️ 练习 3：两层网络
# 把 layers 改成 (32, 16)，再运行整格（训练要等几秒）
layers = (32,)          # ← 改成 (32, 16)
net3 = MLPClassifier(hidden_layer_sizes=layers, max_iter=300, random_state=1)
net3.fit(X_train, y_train)
acc3 = accuracy_score(y_test, net3.predict(X_test))
print("层数结构", layers, "，准确率：", acc3)
```

```python
# 🧪 自检（选做）：做完练习 3 后运行这一格
try:
    if layers == (32,):
        print("⏳ Not yet — 还没完成：先把练习 3 里的 layers 改成 (32, 16)，运行那一格，再回来。")
    elif 0.7 <= acc3 <= 1.0:
        print(f"✅ Passed — 自检通过：两层结构 {layers}，准确率是 {acc3}。")
        print("和一层 32 个时比一比：层数变多不等于更准，这份数据一层就够用了。")
    else:
        print(f"❌ Not quite — 还差一点：准确率是 {acc3}，低得不正常。检查 layers 是不是改成了 (32, 16)。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 3 那一格，再回来运行自检。")
```

## The last thing: how the score was earned

First, tamper with the data. Take one original picture and treat it as one stem-cell clone; copy and slightly deform it a few times, and treat the copies as several photos of the same clone.

**Problem:** Same batch of photos, same model — test it twice with two different splits, a random split （随机拆分） once and a split by original picture once, and see how far apart the two accuracies are.

```python
# 工具箱代码：把 150 张原图各复制成 10 张"照片"
# 复制的办法：整张图挪一格，再撒一点噪点——像同一个克隆换了个位置又拍一张
rng = np.random.default_rng(0)
big_X, big_y, groups = [], [], []
for i in range(150):
    img = digits.images[i].astype(float)
    for c in range(10):
        if c == 0:
            t = img.copy()
        else:
            t = np.roll(np.roll(img, int(rng.integers(-1, 2)), axis=0), int(rng.integers(-1, 2)), axis=1)
            t = t + rng.normal(0, 0.8, t.shape)
        big_X.append(np.clip(t, 0, 16).ravel() / 16.0)
        big_y.append(y[i])
        groups.append(i)          # 记住每张照片是哪张原图的"家人"
big_X = np.array(big_X)
big_y = np.array(big_y)
groups = np.array(groups)
print("原图 150 张，复制后一共", len(big_X), "张")
```

```python
# 看一眼"一家人"：第 1 张原图和它的两张复制品
plt.figure(figsize=(6, 2.2))
for j, k in enumerate([0, 1, 2]):
    plt.subplot(1, 3, j + 1)
    plt.imshow(big_X[k].reshape(8, 8), cmap="gray")
    plt.title("original" if k == 0 else f"copy {k}")
    plt.axis("off")
plt.tight_layout()
plt.show()
print("三张是同一个数字：", big_y[0])
```

```python
# 工具箱代码：考法 A——所有照片混在一起，随机拆
from sklearn.model_selection import GroupShuffleSplit

Xa_train, Xa_test, ya_train, ya_test = train_test_split(big_X, big_y, test_size=0.25, random_state=1)
netA = MLPClassifier(hidden_layer_sizes=(32,), max_iter=300, random_state=1)
netA.fit(Xa_train, ya_train)
accA = accuracy_score(ya_test, netA.predict(Xa_test))
print("考法 A（随机拆）准确率：", accA)
```

```python
# 工具箱代码：考法 B——按原图拆，同一张原图的照片不许跨界
gss = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=1)
train_idx, test_idx = next(gss.split(big_X, big_y, groups))
netB = MLPClassifier(hidden_layer_sizes=(32,), max_iter=300, random_state=1)
netB.fit(big_X[train_idx], big_y[train_idx])
accB = accuracy_score(big_y[test_idx], netB.predict(big_X[test_idx]))
gap = accA - accB
print("考法 B（按原图拆）准确率：", accB)
print("两个分数差了：", round(gap, 3))
```

The gap between them is leaked water. With a random split, the test questions' "family" is sitting in the training set — the model didn't recognise the digits, it recognised familiar faces.

This is the number-one way stem-cell papers come to grief: photos of the same clone split across both sides, and however high the score is, it's fake. From now on, whenever you see any score, ask one question first: how was this split? A bare 99% says nothing at all.

**Exercise 4:** Make the number of copies of each original picture smaller, and see whether the water follows it down.

```python
# ✏️ 练习 4：改复制的份数
# 把 copies 改成 4，再运行整格：重新复制、两种考法各跑一遍（要等几秒）
# 先猜：份数变少，"家人"变少，差距会变大还是变小？猜完再跑
# 提示 1：重点看考法 A 掉了多少
# 提示 2：差距 = A − B，和上面那次的差比一比
copies = 10          # ← 改成 4
rng = np.random.default_rng(0)
s_X, s_y, s_groups = [], [], []
for i in range(150):
    img = digits.images[i].astype(float)
    for c in range(copies):
        if c == 0:
            t = img.copy()
        else:
            t = np.roll(np.roll(img, int(rng.integers(-1, 2)), axis=0), int(rng.integers(-1, 2)), axis=1)
            t = t + rng.normal(0, 0.8, t.shape)
        s_X.append(np.clip(t, 0, 16).ravel() / 16.0)
        s_y.append(y[i])
        s_groups.append(i)
s_X = np.array(s_X)
s_y = np.array(s_y)
s_groups = np.array(s_groups)
Xa_train, Xa_test, ya_train, ya_test = train_test_split(s_X, s_y, test_size=0.25, random_state=1)
netA2 = MLPClassifier(hidden_layer_sizes=(32,), max_iter=300, random_state=1)
netA2.fit(Xa_train, ya_train)
accA4 = accuracy_score(ya_test, netA2.predict(Xa_test))
train_idx, test_idx = next(gss.split(s_X, s_y, s_groups))
netB2 = MLPClassifier(hidden_layer_sizes=(32,), max_iter=300, random_state=1)
netB2.fit(s_X[train_idx], s_y[train_idx])
accB4 = accuracy_score(s_y[test_idx], netB2.predict(s_X[test_idx]))
gap4 = accA4 - accB4
print("份数", copies, "：考法 A 准确率", accA4, "，考法 B 准确率", accB4, "，差距", round(gap4, 3))
```

```python
# 🧪 自检（选做）：做完练习 4 后运行这一格
try:
    if copies == 10:
        print("⏳ Not yet — 还没完成：先把练习 4 里的 copies 改成 4，运行那一格，再回来。")
    elif gap4 < gap:
        print(f"✅ Passed — 自检通过：份数改成 {copies}，差距是 {round(gap4, 3)}，比份数 10 时的 {round(gap, 3)} 小。")
        print("份数越少，能泄漏的'家人'越少，水分越小。")
    else:
        print(f"❌ Not quite — 还差一点：这次差距是 {round(gap4, 3)}，没有比份数 10 时的 {round(gap, 3)} 小。检查 copies 是不是改成了 4。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 4 那一格，再回来运行自检。")
```

## Homework practice （课后作业）

No required homework for this module. Optional （选做， about 10 minutes): run Exercise 4 once more with `copies = 6` and see whether the gap between the two ways of testing lands between the copies = 10 and copies = 4 results.

## Checklist

- [ ] I ran every cell, and I know which cells are toolbox code
- [ ] I can say how today's method differs from yesterday's
- [ ] In Exercise 1 I changed the number of neurons and saw a new accuracy
- [ ] In Exercise 2 I picked a picture and checked the answer with my own eyes
- [ ] In Exercise 3 I tried a two-layer network and saw a new accuracy
- [ ] In Exercise 4 I changed the number of copies and saw the gap between the two ways of testing get smaller
- [ ] (Optional) I reran Exercise 4 with copies = 6 and compared the gap

That is the five days' content. First, making the computer calculate, judge and repeat; then handing data to a model and letting it find the pattern itself. Don't get the order backwards: the first days' basics are exactly what lets you understand what the model is doing today.

## Reference answers (do the exercises first, then look)

<details>
<summary>Click to see the reference answers</summary>

Exercise 1 has no single right answer. The teacher measured one set of numbers: with 8 neurons the accuracy was about 0.96, with 32 about 0.98, with 100 about 0.98 — no further rise, and training took longer instead. That's what "more isn't better" means. Your numbers will differ slightly from this set; that's normal.

Exercise 2 has no standard answer. If the picture you picked is neatly written, the model will basically get it right; if it's untidy, it may guess wrong — your judgement is right and it's wrong, which is normal.

Exercise 3 has no single right answer. The teacher measured: two layers (32, 16) scored basically the same as one layer of 32 (both around 0.98), and trained a bit more slowly. Extra layers are for harder problems; this dataset doesn't need them.

Exercise 4 has no single right answer. The teacher measured: with 10 copies, method A scored about 0.93 and method B about 0.80, a gap of 0.13; with 4 copies, method A scored about 0.77 and method B about 0.78 — the gap basically vanished. Fewer copies also means less data overall, so both scores fall, but A falls far more — the extra that A loses is exactly the water that was leaking. Your numbers will differ slightly; watch the trend.

</details>
