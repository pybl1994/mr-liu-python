# 模块 9：深度学习入门

这一讲老师带着做。深度学习是机器学习里的一种，用的模型叫神经网络。

昨天的方法要人先想好量哪几个数。今天这个不一样：直接把整张图给它，它自己学着看。

## 先看数据

用一份现成的手写数字数据：1797 张小图，每张 8×8 像素，是一个人手写的 0 到 9。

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

把第一张图画出来看：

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

同一个数字，每个人写法都不同。让电脑认这个，比昨天的花难。

## 规矩还是那一条

训练集和测试集分开。还有一条新的：神经网络的训练是慢慢调的，`max_iter` 是最多调多少轮，轮数太少它还没学完。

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

看它错在哪。把认错的图挑出来，答案和它的猜测一起标上：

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

认错的图，大多是写得潦草、或者长得像另一个数字的。人看也会犹豫的那种。

## 自己试试

**练习 1：** 把中间层的神经元个数改掉，看准确率怎么变。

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
        print("⏳ 还没完成：先把练习 1 里的 neurons 改成别的数（比如 8 或 100），运行那一格，再回来。")
    elif 0.7 <= acc2 <= 1.0:
        print(f"✅ 自检通过：神经元改成 {neurons} 个，准确率是 {acc2}。")
        print("和 32 个时比一比：个数不是越多越准，多了还训得慢。")
    else:
        print(f"❌ 还差一点：准确率是 {acc2}，低得不正常。检查 neurons 是不是改成了 4 到 200 之间的整数。")
except NameError:
    print("⏳ 还没完成：先运行练习 1 那一格，再回来运行自检。")
```

**练习 2：** 自己挑一张考试题，让模型猜，你当裁判。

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

## 今天记住的规矩

神经网络不是神经元越多越好，也不是训练越久越好。参数改大，先看准确率涨没涨，再看多花了多少时间。

手机上认脸、认字的模型，和今天这个是同一回事，只是图大得多、层多得多、数据多得多。

**练习 3：** 中间层从一层变两层。`(32, 16)` 的意思是：第一层 32 个神经元，再接一层 16 个。训一个看看，准确率和一层 32 个的比怎么样。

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
        print("⏳ 还没完成：先把练习 3 里的 layers 改成 (32, 16)，运行那一格，再回来。")
    elif 0.7 <= acc3 <= 1.0:
        print(f"✅ 自检通过：两层结构 {layers}，准确率是 {acc3}。")
        print("和一层 32 个时比一比：层数变多不等于更准，这份数据一层就够用了。")
    else:
        print(f"❌ 还差一点：准确率是 {acc3}，低得不正常。检查 layers 是不是改成了 (32, 16)。")
except NameError:
    print("⏳ 还没完成：先运行练习 3 那一格，再回来运行自检。")
```

## 最后一件事：分数是怎么考出来的

先把数据动个手脚。一张原图，当成一个干细胞克隆；把它复制变形几次，当成同一个克隆拍的好几张照片。

**问题：** 同一批照片、同一个模型，换两种拆法各考一次——随机拆一次，按原图拆一次——看两个准确率差多少。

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

差出来的这一截，是泄漏的水分。随机拆的时候，考题的"家人"就坐在训练集里，模型不是认出了数字，是认出了熟脸。

干细胞论文里第一翻车点就是这个：同一个克隆的照片拆到两边，分数再高也是假的。以后看任何分数，先问一句：这是怎么拆的？一个光秃秃的 99%，什么都不说明。

**练习 4：** 把每张原图复制的份数改小，看水分跟着变不变。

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
        print("⏳ 还没完成：先把练习 4 里的 copies 改成 4，运行那一格，再回来。")
    elif gap4 < gap:
        print(f"✅ 自检通过：份数改成 {copies}，差距是 {round(gap4, 3)}，比份数 10 时的 {round(gap, 3)} 小。")
        print("份数越少，能泄漏的'家人'越少，水分越小。")
    else:
        print(f"❌ 还差一点：这次差距是 {round(gap4, 3)}，没有比份数 10 时的 {round(gap, 3)} 小。检查 copies 是不是改成了 4。")
except NameError:
    print("⏳ 还没完成：先运行练习 4 那一格，再回来运行自检。")
```

## 自查清单

- [ ] 我运行过每一格，知道哪几格是工具箱代码
- [ ] 我说得出今天的方法和昨天的方法差在哪
- [ ] 练习 1 我改了神经元个数，看到了新的准确率
- [ ] 练习 2 我挑过一张图，亲眼对过答案
- [ ] 练习 3 我试了两层网络，看到了新的准确率
- [ ] 练习 4 我改过复制的份数，看到两种考法的差距变小

五天的内容到这里。先是让电脑算数、做判断、重复做事，再是把数据交给模型，让它自己找规律。顺序别弄反：前面几天的基本功，就是为了今天看得懂模型在干什么。

## 参考答案（先做后看）

<details>
<summary>点开看参考答案</summary>

练习 1 没有唯一答案。老师实测过一组数：神经元 8 个时准确率约 0.96，32 个时约 0.98，100 个时约 0.98，没有再涨，训练时间反而变长——这就是“不是越多越好”的意思。你跑出来的数会和这组略有不同，正常。

练习 2 没有标准答案。挑到的图如果写得正，模型基本能猜对；写得潦草的，它可能猜错，你的判断是对的、它错了，这很正常。

练习 3 没有唯一答案。老师实测：两层 (32, 16) 的准确率和一层 32 个的基本一样（都在 0.98 上下），训练还更慢一点。层数是拿来对付更难的问题的，这份数据用不上。

练习 4 没有唯一答案。老师实测：份数 10 时考法 A 约 0.93、考法 B 约 0.80，差 0.13；份数改成 4，考法 A 约 0.77、考法 B 约 0.78，差距基本没了。份数变少，数据总量也变少，两个分数都会掉，但 A 掉得多得多——A 多掉的那一截，就是原来泄漏的水分。你跑出来的数会略有不同，看趋势就行。

</details>
