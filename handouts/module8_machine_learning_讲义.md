# Module 8: First Steps in Machine Learning

The teacher leads this module — you don't write it from scratch yourself. Watch the teacher's demonstration first, run it through once, then change one thing and see how the result moves.

Machine learning （机器学习） means letting the computer find the pattern in examples by itself. The more examples you give it, the more reliable the pattern it finds usually is.

How this module is laid out: this is a demonstration lesson — the toolbox cells are run through in class, and the Try-it-yourself exercises are **In-class practice （课堂练习）**, done in the lesson by changing one thing at a time. There is no required homework; the checklist has one optional item.

## Look at the data first

We'll use a ready-made dataset: 150 iris flowers, each with 4 numbers measured (the lengths and widths of the sepals and petals), and each labelled with which kind of flower it is.

The goal: give it only the 4 numbers, and let the computer guess which kind of flower it is.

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

Numbers stand in for the kinds: 0, 1, 2 are the setosa, versicolor and virginica flowers. The names don't matter; just remember that the numbers and the flowers correspond.

Look at the average size of each kind:

```python
# 按种类分组求平均，模块 6 学过 groupby
print(flowers.groupby("种类").mean())
```

The petal length and petal width columns are where the three kinds differ most. When a computer looks for a pattern, differences like these are what it's looking for.

## The rule: training and testing stay separate

Split the 150 flowers into two piles: one pile for the computer to learn from (the training set （训练集）), one pile kept back to test it (the test set （测试集）). When it's tested, it mustn't peek.

The mistake beginners make most: testing yourself on questions you've already studied. The score is inflated, and a new question exposes it at once.

```python
# 工具箱代码：随机分堆，110 朵训练、40 朵考试
# test_size=40 是考试题的数量，这个数待会儿要改
from sklearn.model_selection import train_test_split

X = flowers[["花萼长", "花萼宽", "花瓣长", "花瓣宽"]]   # 给电脑看的 4 个数
y = flowers["种类"]                                    # 答案
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=40, random_state=1)
print("训练集：", len(X_train), "朵；测试集：", len(X_test), "朵")
```

## Train a model

We'll use a model （模型） called a decision tree （决策树）. The way it finds patterns is much like a person working through multiple-choice questions: first ask whether the petal is long enough, then whether it's wide enough, asking its way down until it gives an answer.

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

An accuracy （准确率） of 1.0 means all correct; 0.9 means 36 out of 40 flowers right. Draw this tree out and look at which questions it actually asked:

```python
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

plt.figure(figsize=(11, 4))
plot_tree(tree, feature_names=["花萼长", "花萼宽", "花瓣长", "花瓣宽"],
          class_names=["setosa", "versicolor", "virginica"], filled=True, fontsize=8)
plt.show()
```

Every box on the tree is a question. If you can't follow it, that's fine — remember one thing: the model isn't memorising answers; it worked out its own sequence of judgements.

## In-class practice （课堂练习）— follow along in the lesson （课上跟着做）

**Exercise 1:** Make the tree's maximum depth （深度） smaller and watch how the accuracy changes. The depth is the most questions the tree is allowed to ask.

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
        print("⏳ Not yet — 还没完成：先把练习 1 里的 None 改成一个数字（比如 2），运行那一格，再回来。")
    elif 0.7 <= acc2 <= 1.0:
        print(f"✅ Passed — 自检通过：深度限制成 {tree2.max_depth}，准确率是 {acc2}。")
        print("深度变小，树问的问题变少，准确率可能下降，也可能不变——看数据本身好不好分。")
    else:
        print(f"❌ Not quite — 还差一点：准确率是 {acc2}，不太对。检查 max_depth 是不是改成了 1 到 5 之间的数字。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 1 那一格，再回来运行自检。")
```

**Exercise 2:** Give the model a new flower and let it guess the kind. The 4 numbers below were made up by the teacher — change any one of them, guess again, and see whether the answer changes.

```python
# ✏️ 练习 2：预测一朵新花
# new_flower 里依次是 [花萼长, 花萼宽, 花瓣长, 花瓣宽]，改几个数试试
new_flower = [[5.0, 3.0, 1.5, 0.3]]      # ← 改这里的数
names = ["setosa", "versicolor", "virginica"]
guess = tree.predict(new_flower)[0]
print("模型猜的是：", names[guess])
```

A flower with short, narrow petals is basically a setosa; one with especially long petals is mostly a virginica. When you change the numbers, you're really testing the model's boundaries for it.

## The rules to remember from today

The training set is for learning, the test set is for testing, and the two piles must never mix. And an accuracy can be too high to trust: if the test set comes back all correct, first ask yourself whether the answers leaked to it somehow.

### In-class practice, one more （课堂练习）: the split, in your hands

This is the `train_test_split` （训练集/测试集划分） from the start of the lesson — the rule above says why the two piles must never mix; now change the split yourself and watch the accuracy.

**Exercise 3:** Change the number of test questions from 40 flowers to 80 and see whether the accuracy changes. Write the splitting and training code by copying the earlier cells, and change `test_size` to 80.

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
        print("⏳ Not yet — 还没完成：先把练习 3 里的 test_size 改成 80，运行那一格，再回来。")
    elif 0.7 <= acc3 <= 1.0:
        print(f"✅ Passed — 自检通过：考试题 {len(X_test3)} 朵，准确率是 {acc3}。")
        print("和 40 朵时比一比：考试题变多，训练用的花变少，分数通常会动一点。")
    else:
        print(f"❌ Not quite — 还差一点：准确率是 {acc3}，不太对。检查 test_size 是不是改成了 80。")
except NameError:
    print("⏳ Not yet — 还没完成：先运行练习 3 那一格，再回来运行自检。")
```

## Checklist

- [ ] I ran every cell, and I know which cells are toolbox code
- [ ] I can say what the training set and the test set are each for
- [ ] In Exercise 1 I changed the depth and saw a new accuracy
- [ ] In Exercise 2 I changed a number and the model gave me an answer
- [ ] In Exercise 3 I changed the number of test questions and saw a new accuracy
- [ ] (Optional homework, about 10 minutes) I redid Exercise 1 with another depth and Exercise 3 with another test size, and compared the accuracies

The model in this module used only 4 numbers and 150 flowers. Real projects have many more numbers and much messier data — the method is the same set of moves.

## Reference answers (do the exercises first, then look)

<details>
<summary>Click to see the reference answers</summary>

Exercise 1 has no single right answer. With `max_depth=2` the accuracy is around 0.95, close to the unlimited-depth result — this dataset can be separated pretty well by the first two questions alone. Set the depth to 1 and the accuracy drops noticeably.

Exercise 2 has no single right answer either. To judge whether it's right, look at petal length and petal width: both small → setosa; both large → virginica; in between → most likely versicolor.

Exercise 3 has no single right answer. With 80 test flowers, only 70 flowers are left for training; the teacher measured an accuracy of about 0.925, a bit lower than the 0.975 with 40 test flowers — fewer training flowers, a slightly lower score, that's normal. What changed isn't the model; it's the number of questions and the amount of training.

</details>
