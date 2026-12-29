# Mr. Liu's Tutorial: From Python to Machine Learning for Beginners

By Binghan (Mr. Liu) — [Binghan & Friends](https://binghanliu.com/).

**Background.** In 2026, AI writes most of the code — traditional programming, memorising syntax and typing everything by hand, is being replaced. What still matters is understanding what code does and judging whether it is right. So I designed this course: **7 days, from zero to working knowledge** — the Python basics and the machine-learning basics, in the shortest time, with zero pain.

**What this course is for.** Ten modules that take you from zero to: using Python on your own, reading code an AI writes for you and judging whether it actually does what it claims (the core skill of "vibe coding"), and a first round of machine learning — what it is, and how to practise it. Modules 0–7 are the foundation; Module 7 is a complete mini project; Modules 8–9 are teacher-led demos of machine learning and deep learning.

Every module is self-explanatory: short explanations, examples, exercises, self-checks. **Self-study is welcome** — open Module 0 and go. I also teach this course directly, with systematic walkthroughs and specialised training, to students in my youth-research programme.

This repo holds only the notebooks and this README.

## Start in the cloud (recommended)

Nothing to install. You practise in Google Colab, in your browser:

1. Open [Google Colab](https://colab.research.google.com) and sign in with a Google account.
2. **File → Open notebook → GitHub tab** → search `pybl1994/mr-liu-python` → choose the module.
3. **File → Save a copy in Drive** — do this first, every time. Work in your copy; without one, your changes disappear when the page closes.

Work on a computer in Chrome (a phone screen is too small for code), from the top cell down — later cells use earlier results. Start at Module 0 and go in order.

## Or work locally

If you prefer your own machine:

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"** during setup.
2. In a terminal, install the libraries: `pip install notebook numpy pandas matplotlib scikit-learn`
3. Download the notebooks from this repo (the green **Code** button → **Download ZIP**, or one file at a time).
4. In the folder with the notebooks, run `jupyter notebook`. Your browser opens; click a module and start. Press `Ctrl + C` in the terminal when you're done.

The content is identical either way. If the setup fights back, switch to Colab and keep learning — the tool is not the point.

## Self-checks and answers

After each exercise there is a **self-check** cell. Run it and it tells you where you stand:

- ⏳ **Not yet** — the exercise isn't finished (or an earlier cell hasn't run).
- ❌ **Not quite** — something is off; the message says what to look at.
- ✅ **Passed** — your result matches.

Don't read the self-check's code before trying the exercise — it's there to judge your answer, not to give it away.

**Answers:** every module ends with folded reference answers. Do the exercise first, then open them and compare, line by line. That checking-it-yourself step is where a lot of the learning happens.

**Self-test pack:** a companion set of online review questions — flashcards and quizzes for every module, including a set built on the Module 7 project — lives at [binghanliu.com/review/python](https://binghanliu.com/review/python/). Questions you get wrong are collected in a wrong-answer book in your browser, so you can redo them later.

Each module takes about 1–2 hours; Modules 2, 3, 6 and 7 can split across two sittings. The video slot at the top of a module is a placeholder until that lesson is recorded — skip it and start from the explanations. Handouts (a PDF of each module) and a one-page cheat sheet are sent by the teacher.

## Course map

| Module | Notebook file | Topic | What's in it |
|---|---|---|---|
| Module 0 | `module0_hello_python.ipynb` | Getting set up & your first line of code | What Python is, running your first line in Colab, comments |
| Module 1 | `module1_variables_and_types.ipynb` | Variables and data types | Variables, int/float/str/bool, arithmetic, f-strings |
| Module 2 | `module2_conditions_and_loops.ipynb` | Conditions and loops | if/elif/else, for, while, break/continue, the step in range, enumerate |
| Module 3 | `module3_lists_and_dicts.ipynb` | Lists and dictionaries | Indexing and slicing, list statistics, insert/remove/pop, sorting, dictionaries, "dictionaries in a list", tuples and sets |
| Module 4 | `module4_functions.ipynb` | Functions | def, parameters and defaults, return vs print |
| Module 5 | `module5_strings_and_files.ipynb` | Strings and the idea of files | String methods, split/join, what files and CSV are, parsing a mock CSV |
| Module 6 | `module6_numpy_pandas.ipynb` | First steps with NumPy & Pandas | Whole-array arithmetic, DataFrame, filtering/sorting/a first look at grouping, matplotlib plots (line/bar/scatter/showing images) |
| Module 7 | `module7_mini_project.ipynb` | A mini project | One complete data exploration: question → data → statistics → chart → conclusion |
| Module 8 | `module8_machine_learning.ipynb` | Machine learning: the iris decision tree | Training set kept separate from test set, decision trees, accuracy, changing max_depth (teacher-led demo) |
| Module 9 | `module9_deep_learning.ipynb` | Deep learning: handwritten digits | Neural networks (MLP), hidden layers, looking at the pictures the model gets wrong, two ways of testing: random split vs split by group (teacher-led demo) |

After the course: more practice on [Exercism's Python track](https://exercism.org/tracks/python); machine learning next with Microsoft's `ML-For-Beginners` (GitHub, MIT); or a real-data mini project of your own, in the shape of Module 7.

## Licence

Text (explanations, handouts, cheat sheet): [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Code (examples and exercises): [MIT](https://opensource.org/license/mit/).

- The exoplanet and weather data in Modules 6–7 are teaching examples, not scientific data to cite.

## Credits

All text and code are original. Some exercise types were adapted from *Think Python 2* by Allen B. Downey (CC BY-NC-SA 3.0); the notebook form was benchmarked against Ma Ge's `python-beginner` (MIT).

---

# 中文版

作者 Binghan（刘老师）——[Binghan & Friends](https://binghanliu.com/)。

**背景。** 2026 年，AI 的发展几乎代替了传统编程——背语法、逐行手敲代码，正在被淘汰。真正还重要的，是看懂代码在做什么、判断它对不对。所以我设计了这门课：**7 天从零到掌握**，用最短的时间、零痛苦，学完 Python 基础和机器学习基础。

**这套课是做什么的。** 共 10 个模块，带你从零开始做到三件事：能自己动手用 Python；能看懂 AI 替你写的代码、判断它是不是真的做了它声称的事（这就是 vibe coding 最核心的能力）；对机器学习有第一轮认识——知道它是什么，并且亲手练过。Module 0–7 是基础，Module 7 是一个完整的小项目，Module 8–9 是机器学习与深度学习的老师带看演示。

每个模块都是自解释的：短讲解、示例、练习、自检，顺着走就能学。**欢迎自学**——打开 Module 0 就可以开始。我也会给我的青少年科研规划生系统讲解这套课，并做专项培训。

这个仓库里只有 notebook 和这份 README。

## 云端练习（推荐）

不用装任何东西，在浏览器里用 Google Colab 练：

1. 打开 [Google Colab](https://colab.research.google.com)，用 Google 账号登录。
2. **File → Open notebook → GitHub 标签页** → 搜索 `pybl1994/mr-liu-python` → 选你要学的模块。
3. **File → Save a copy in Drive**——每次先做这一步。在副本里学；不存副本，页面一关，你的修改就没了。

用电脑、Chrome 浏览器学（手机屏幕写代码太小），从第一格往下走——后面的格子要用前面的结果。从 Module 0 开始，按顺序来。

## 本地练习

如果你更想在自己的电脑上练：

1. 从 [python.org](https://www.python.org/downloads/) 安装 Python 3.10 或更新版本。Windows 安装时勾选 **"Add python.exe to PATH"**。
2. 打开终端，安装需要的库：`pip install notebook numpy pandas matplotlib scikit-learn`
3. 从本仓库下载 notebook（绿色 **Code** 按钮 → **Download ZIP**，或逐个文件下载）。
4. 在 notebook 所在的文件夹里运行 `jupyter notebook`，浏览器会自动打开，点开模块就能学；学完在终端按 `Ctrl + C` 停掉。

内容两种方式完全一样。装环境卡住了，就回云端继续学——工具不是重点。

## 自检与答案

每道练习后面都有一格**自检**。运行它，它会告诉你做到哪一步了：

- ⏳ **还没完成**——练习没做完（或前面的格子还没运行）。
- ❌ **还差一点**——有地方不对，提示里会说该看哪里。
- ✅ **通过**——你的结果对上了。

先做练习，再运行自检；自检格的代码先别看，它是用来判你的答案的，不是用来给答案的。

**答案：** 每个模块末尾都有折叠起来的参考答案。先自己做完，再打开逐行核对——自己验证这一步，本身就是学习的一大半。

**自测包：** 网站上有一套配套的在线自测题（闪卡＋测验，覆盖每个模块，包括围绕 Module 7 项目的一组题）：[binghanliu.com/review/python](https://binghanliu.com/review/python/)。答错的题会自动收进你浏览器里的错题本，可以以后重做。

每个模块约 1–2 小时，Module 2、3、6、7 可以分两次学。模块开头的视频位在录课之前是占位符，跳过它、直接从讲解开始即可。讲义（每个模块一份 PDF）和一页速查表由老师发放。

## 课程地图

| 模块 | 文件 | 主题 | 内容 |
|---|---|---|---|
| Module 0 | `module0_hello_python.ipynb` | 环境与第一行代码 | Python 是什么、在 Colab 里跑第一行、注释 |
| Module 1 | `module1_variables_and_types.ipynb` | 变量与数据类型 | 变量、int/float/str/bool、运算、f-string |
| Module 2 | `module2_conditions_and_loops.ipynb` | 条件与循环 | if/elif/else、for、while、break/continue、range 的步长、enumerate |
| Module 3 | `module3_lists_and_dicts.ipynb` | 列表与字典 | 索引与切片、列表统计、insert/remove/pop、排序、字典、"列表里的字典"、元组与集合 |
| Module 4 | `module4_functions.ipynb` | 函数 | def、参数与默认值、return 与 print 的区别 |
| Module 5 | `module5_strings_and_files.ipynb` | 字符串与文件的概念 | 字符串方法、split/join、文件与 CSV 是什么、解析一份模拟 CSV |
| Module 6 | `module6_numpy_pandas.ipynb` | NumPy 与 Pandas 入门 | 整组数组运算、DataFrame、筛选/排序/分组初探、matplotlib 画图（折线/柱状/散点/显示图片） |
| Module 7 | `module7_mini_project.ipynb` | 小项目 | 一次完整的数据探索：问题 → 数据 → 统计 → 图表 → 结论 |
| Module 8 | `module8_machine_learning.ipynb` | 机器学习：鸢尾花决策树 | 训练集与测试集分开、决策树、准确率、改 max_depth（老师带看演示） |
| Module 9 | `module9_deep_learning.ipynb` | 深度学习：手写数字 | 神经网络（MLP）、隐藏层、看模型认错的图片、两种测法：随机划分 vs 按组划分（老师带看演示） |

学完之后：去 [Exercism 的 Python 轨道](https://exercism.org/tracks/python) 继续刷题；机器学习进阶看微软的 `ML-For-Beginners`（GitHub，MIT）；或者仿照 Module 7 的样子，用真实数据做一个属于你自己的小项目。

## 许可证

文字（讲解、讲义、速查表）：[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)。代码（示例与练习）：[MIT](https://opensource.org/license/mit/)。

- Module 6、7 里的系外行星与天气数据是教学示例数据，不能当作科学数据引用。

## 致谢

全部文字与代码均为原创。部分练习题型改编自 Allen B. Downey 的 *Think Python 2*（CC BY-NC-SA 3.0）；notebook 的形态对标马哥的 `python-beginner`（MIT）。
