# 模块 8：机器学习入门

这一讲老师带着做，不用自己从头写。先看老师演示，运行一遍，再改一个地方看结果怎么变。

机器学习是让电脑从例子里自己找规律。例子给得越多，它找的规律一般越靠谱。

## 先看数据

用一份现成数据：150 朵鸢尾花，每朵量了 4 个数（花萼和花瓣的长、宽），还标好了是哪一种花。

目标：只给 4 个数，让电脑猜是哪一种花。

```python
# 工具箱代码：把数据读进来，变成前几天学过的表格（DataFrame）
# 这一格不用改，运行就行
from sklearn.datasets import load_iris
import pandas as pd

iris = load_iris()
flowers = pd.DataFrame(iris.data, columns=["花萼长", "花萼宽", "花瓣长", "花瓣宽"])
flowers["种类"] = iris.target          # 种类先用数字 0、1、2 代替
print(flowers.head())
print("一共", len(flowers), "朵花")
print(flowers["种类"].value_counts())  # 每种各有多少朵
```

种类用数字代替：0、1、2 分别是 setosa、versicolor、virginica 三种花。名字不重要，先记住数字和花是对应的就行。

看一眼每种花的平均大小：

```python
# 按种类分组求平均，模块 6 学过 groupby
print(flowers.groupby("种类").mean())
```

花瓣长、花瓣宽这一列，三种花差得最开。电脑找规律，找的就是这种差别。

## 规矩：训练和考试要分开

把 150 朵分成两堆：一堆给电脑学习（训练集），一堆留着考它（测试集），考的时候不能偷看。

新手最常犯的错：拿学过的题考自己，分数虚高，换新题就露馅。

```python
# 工具箱代码：随机分堆，110 朵训练、40 朵考试
# test_size=40 是考试题的数量，这个数待会儿要改
from sklearn.model_selection import train_test_split

X = flowers[["花萼长", "花萼宽", "花瓣长", "花瓣宽"]]   # 给电脑看的 4 个数
y = flowers["种类"]                                    # 答案
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=40, random_state=1)
print("训练集：", len(X_train), "朵；测试集：", len(X_test), "朵")
```

## 训练一个模型

用一种叫决策树的模型。它找规律的方式和人做选择题差不多：先问花瓣长够不够长，再问花瓣宽够不够宽，一路问下去，最后给出答案。

```python
# 工具箱代码：训练 + 考试 + 看分数
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

tree = DecisionTreeClassifier(random_state=1)
tree.fit(X_train, y_train)                 # 学习这一步叫 fit
answers = tree.predict(X_test)             # 让它考一次试
acc = accuracy_score(y_test, answers)      # 对了多少，除以总数
print("准确率：", acc)
```

准确率 1.0 是全对，0.9 是 40 朵里对 36 朵。把这棵树画出来，看它到底问了哪几个问题：

```python
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

plt.figure(figsize=(11, 4))
plot_tree(tree, feature_names=["花萼长", "花萼宽", "花瓣长", "花瓣宽"],
          class_names=["setosa", "versicolor", "virginica"], filled=True, fontsize=8)
plt.show()
```

树上每个框是一个问题。看不懂没关系，记住一件事：模型不是背答案，它是自己总结出了一串判断顺序。

## 自己试试

**练习 1：** 把树的最大深度改小，看准确率怎么变。深度就是树最多能问几个问题。

```python
# ✏️ 练习 1：限制树的最大深度
# 把下面 max_depth 后面的 None 改成一个小数字，比如 2，再运行整格
tree2 = DecisionTreeClassifier(max_depth=None, random_state=1)   # ← 改这一行的 None
tree2.fit(X_train, y_train)
acc2 = accuracy_score(y_test, tree2.predict(X_test))
print("限制深度后的准确率：", acc2)
```

```python
# 🧪 自检（选做）：做完练习 1 后运行这一格
try:
    if tree2.max_depth is None:
        print("⏳ 还没完成：先把练习 1 里的 None 改成一个数字（比如 2），运行那一格，再回来。")
    elif 0.7 <= acc2 <= 1.0:
        print(f"✅ 自检通过：深度限制成 {tree2.max_depth}，准确率是 {acc2}。")
        print("深度变小，树问的问题变少，准确率可能下降，也可能不变——看数据本身好不好分。")
    else:
        print(f"❌ 还差一点：准确率是 {acc2}，不太对。检查 max_depth 是不是改成了 1 到 5 之间的数字。")
except NameError:
    print("⏳ 还没完成：先运行练习 1 那一格，再回来运行自检。")
```

**练习 2：** 给模型一朵新花，让它猜种类。下面 4 个数是老师编的，你改掉任意一个数，再猜一次，看答案变不变。

```python
# ✏️ 练习 2：预测一朵新花
# new_flower 里依次是 [花萼长, 花萼宽, 花瓣长, 花瓣宽]，改几个数试试
new_flower = [[5.0, 3.0, 1.5, 0.3]]      # ← 改这里的数
names = ["setosa", "versicolor", "virginica"]
guess = tree.predict(new_flower)[0]
print("模型猜的是：", names[guess])
```

花瓣又短又窄的，基本是 setosa；花瓣特别长的，多半是 virginica。你改数的时候，其实在替模型试边界。

## 今天记住的规矩

训练集学、测试集考，两堆不能混。准确率不是越高越好到要怀疑：测试集要是全对，先想想是不是把答案漏给它了。

**练习 3：** 考试题从 40 朵改成 80 朵，准确率变不变。分堆和训练的代码照前面的格子写过来，把 test_size 改成 80。

```python
# ✏️ 练习 3：改考试题数量
# 把前面分堆、训练的代码合到这里，test_size 改成 80
X_train3, X_test3, y_train3, y_test3 = train_test_split(X, y, test_size=40, random_state=1)   # ← 把 40 改成 80
tree3 = DecisionTreeClassifier(random_state=1)
tree3.fit(X_train3, y_train3)
acc3 = accuracy_score(y_test3, tree3.predict(X_test3))
print("考试题", len(X_test3), "朵，准确率：", acc3)
```

```python
# 🧪 自检（选做）：做完练习 3 后运行这一格
try:
    if len(X_test3) == 40:
        print("⏳ 还没完成：先把练习 3 里的 test_size 改成 80，运行那一格，再回来。")
    elif 0.7 <= acc3 <= 1.0:
        print(f"✅ 自检通过：考试题 {len(X_test3)} 朵，准确率是 {acc3}。")
        print("和 40 朵时比一比：考试题变多，训练用的花变少，分数通常会动一点。")
    else:
        print(f"❌ 还差一点：准确率是 {acc3}，不太对。检查 test_size 是不是改成了 80。")
except NameError:
    print("⏳ 还没完成：先运行练习 3 那一格，再回来运行自检。")
```

## 自查清单

- [ ] 我运行过每一格，知道哪几格是工具箱代码
- [ ] 我说得出训练集和测试集分别干什么
- [ ] 练习 1 我改了深度，看到了新的准确率
- [ ] 练习 2 我改过数字，模型给过我一个答案
- [ ] 练习 3 我改了考试题数量，看到了新的准确率

这一讲的模型只用了 4 个数、150 朵花。真实项目里数更多、数据更乱，做法是同一套。

## 参考答案（先做后看）

<details>
<summary>点开看参考答案</summary>

练习 1 没有唯一答案。`max_depth=2` 时准确率约 0.95 上下，和不限深度时接近，说明这份数据靠前两个问题就能分得差不多。深度改成 1，准确率会明显掉。

练习 2 同样没有唯一答案。判断对不对，看花瓣长和花瓣宽：两个都小 → setosa；都大 → virginica；中间 → versicolor 的可能性大。

练习 3 没有唯一答案。考试题 80 朵时，训练只剩 70 朵花，老师实测准确率约 0.925，比 40 朵时的 0.975 低一点——训练的花少了，分数掉一点，正常。变的不是模型，是题量和训练量。

</details>
