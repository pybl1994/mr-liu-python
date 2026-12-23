# 零基础 Python：边学边做

我是 Binghan。这套教程是我给完全零基础的学生写的，一共 8 讲，每讲一个 Jupyter Notebook，在浏览器里打开就能学，不用先装软件。每讲先看一小段讲解，运行几格代码，再做几道自己写的练习。

下载和提问去 GitHub 仓库：[github.com/pybl1994/mr-liu-python](https://github.com/pybl1994/mr-liu-python)。网站上也有这一课：[Binghan & Friends](https://pybl1994.github.io/) 的 Learning Resources → Computing。

## 怎么开始

先记住三件事。用电脑学，浏览器用 Chrome，手机屏幕太小，代码格不好操作。从模块 0 开始按顺序学，不要跳讲，后面的讲默认你学过前面的。老师一次只发当前这一讲的 `.ipynb` 文件，外加这一讲的讲义 PDF（可选）。学完交回、反馈完，再发下一讲。手里有整个教程包也一样，只打开当前讲次的文件。

### 方式一：Google Colab（推荐，不用装任何东西）

1. 把老师发的 `.ipynb` 文件下载到电脑上，记住存在哪个文件夹，不要改文件名。
2. 打开 [Google Colab](https://colab.research.google.com)，用 Google 账号登录。没有 Google 账号，先告诉老师，不要自己卡在这里。
3. 点左上角菜单「文件 → 打开笔记本」，在弹出的窗口里选「上传」标签页，把文件拖进去，或点选上传。
4. 打开后先存一份自己的副本：菜单「文件 → 在云端硬盘中保存副本」。之后就在副本里学，改动会自动保存。不存副本，关掉页面改动就没了。这一步最容易漏，别漏。
5. 从最上面一格开始，从上到下学。文字格读一读，代码格点左边的 ▶ 运行，或按 `Shift + Enter`。不要跳着运行，后面的格子要用前面算出的结果，跳跑会报「变量不存在」。
6. 遇到「自己试试」的练习，先自己写，再运行。紧跟着的「自检」格运行一下就知道对不对：⏳ 是还没做完，❌ 是还差一点，提示里会写差在哪，✅ 是通过。先别读自检格的代码。
7. 每讲开头的视频区如果还是「【视频链接待替换】」的占位文字，直接跳过，从讲解开始学，不用等。
8. 中途休息没关系，记下学到哪一格。下次打开副本，先从最上面重新运行到那一格，再继续。云端电脑重启后，之前算出的结果会被清空，这是正常的，不是你弄坏了。
9. 每讲最后有「自查清单」。不用在文件里打勾，心里逐条确认「这个我会」就行。有不会的，记下来写进反馈。

### 方式二：本地 Jupyter（老师明确让你用时才用）

零基础默认用方式一，不要自己折腾安装。老师让你用本地的话：电脑装好 Python 3.10 以上，在终端运行 `pip install notebook numpy pandas matplotlib`，再在教程文件夹里运行 `jupyter notebook`，浏览器会自动打开，点 `.ipynb` 文件就能学。学完在终端按 `Ctrl + C` 停掉。内容和 Colab 一样。

### 每讲长什么样

每讲的结构都一样：讲解视频占位（有链接就先看，没有就跳过）、讲解和示例、自己试试、自检、常见报错、自查清单、折叠的参考答案。参考答案先做后看。

每讲大约 1 到 2 小时。模块 2、3、6、7 偏长，可以分两次学完。卡住超过 10 分钟，先看本讲的「常见报错」。还不行，把报错的最后一行截图发给老师，并说明卡在第几讲、哪个练习。

## 学完一讲，交回什么

两样东西发给老师，微信就行。老师确认后再发下一讲。

一是学完的笔记本文件：在 Colab 里点「文件 → 下载 → 下载 .ipynb」，把下载下来的文件发给老师，文件名不用改。实在下载不了，就截三张图：每道「自己试试」练习格的运行结果、自检格的 ✅ 或 ❌ 结果。

二是反馈四问。复制下面的模板，逐条填，写短句就行：

```
【模块 X 反馈】
1. 卡住的地方：（哪一格/哪道练习，停了大概多久，最后怎么过去的；没卡住就写「没卡住」）
2. 实际用时：（大约几小时几分钟）
3. 看不懂的词：（哪个术语或哪句话；没有就写「没有」）
4. 练习完成情况：（「自己试试」做了几道、哪道没做出来、自检格是 ✅ 还是 ❌）
```

## 课程目录

| 讲 | 笔记本文件 | 主题 | 内容 |
|---|---|---|---|
| 模块 0 | `module0_hello_python.ipynb` | 环境与第一行代码 | Python 是什么、用 Colab 运行第一行代码、注释 |
| 模块 1 | `module1_variables_and_types.ipynb` | 变量与数据类型 | 变量、int/float/str/bool、运算、f-string |
| 模块 2 | `module2_conditions_and_loops.ipynb` | 条件与循环 | if/elif/else、for、while、break/continue、range 步长、enumerate |
| 模块 3 | `module3_lists_and_dicts.ipynb` | 列表与字典 | 索引与切片、列表统计、insert/remove/pop、排序、字典、"列表装字典"、元组与集合 |
| 模块 4 | `module4_functions.ipynb` | 函数 | def、参数与默认值、return 与 print 的区别 |
| 模块 5 | `module5_strings_and_files.ipynb` | 字符串与文件概念 | 字符串方法、split/join、文件与 CSV 的概念、模拟解析 CSV |
| 模块 6 | `module6_numpy_pandas.ipynb` | NumPy 与 Pandas 入门 | 数组整体运算、DataFrame、筛选/排序/分组前奏、matplotlib 画图（折线/柱状/散点/显示图片） |
| 模块 7 | `module7_mini_project.ipynb` | 小项目 | 走完一次完整数据探索：问题→数据→统计→图→结论 |
| 模块 8 | `module8_machine_learning.ipynb` | 机器学习：鸢尾花决策树 | 训练集与测试集分开、决策树、准确率、改 max_depth 看变化（演示讲） |
| 模块 9 | `module9_deep_learning.ipynb` | 深度学习：手写数字 | 神经网络（MLP）、隐藏层、看模型认错的图、两种考法：随机拆分与按组拆分（演示讲） |

模块 8、9 是演示讲，由老师带着做，不用自己从头写，不算在前面的 8 讲里。先把 8 讲学完，这两讲上课时跟着老师跑一遍就行。

## 讲义和速查表

每一讲都有一份讲义，内容和笔记本一致，在 `handouts/` 文件夹里，文件名与笔记本对应（`module0_hello_python_讲义.pdf` 等），另有同名的 `.md` 源文件。还有一张一页的速查表：`handouts/cheatsheet_python_速查表.pdf`，覆盖全课的语法，可以打印出来放在手边。想自己改讲义，改 `.md`；或者改笔记本后运行 `python make_pdfs.py` 重新生成。

## 常见问题

**没有 Google 账号，用不了 Colab 怎么办？**
先告诉老师，别自己卡住。也可以改用方式二（本地 Jupyter），内容一样。

**每讲开头的视频还是占位，能学吗？**
能。直接跳过，从讲解开始学。讲解文字本身是完整的，视频以后补。

**自检格是 ❌ 怎么办？**
提示里会写差在哪。回练习格改完，再运行一次自检。还是不行，展开本讲最后的参考答案对照，看完合上，自己重写一遍。

**参考答案能直接抄吗？**
不行。先自己做，卡住 10 分钟以上再展开看。抄一遍，等于这一道没练。

**能跳讲吗？先学模块 6 行不行？**
不行。后面的讲默认你学过前面的，跳讲会在奇怪的地方报错。

**学完 8 讲是什么水平？**
能读懂、能改动简单的 Python 程序，能自己写小的数据处理脚本：读表、筛选、统计、画图。这离熟练还远，后面靠自己多写。

**手机上能学吗？**
不建议。代码格在手机上不好操作，用电脑。

## 学完之后往哪走

8 讲学完，按兴趣选一条：

- 数据方向（进阶讲）：读真实 CSV 文件、数据清洗、更多图表。是模块 5、7 的加深，等老师发进阶讲。
- 机器学习入门：微软的 ML-For-Beginners，在 GitHub 搜 `microsoft/ML-For-Beginners`（MIT 开源）。每课是讲义加练习，接在这套后面。
- 多练手：Exercism 的 Python 练习（https://exercism.org/tracks/python），一百五十道左右带自动测试的练习，按概念一道道解锁。用它做本教程之外的加练。
- 科研数据课题：后半程例子里用的行星、天气数据不是随便选的。学完之后，可以拿真实数据做一个小课题。

## 文件清单

```
python-tutorial/
├── README.md                       学员先看这个
├── module0_hello_python.ipynb      模块 0 到 7 的笔记本（Colab / Jupyter 都能打开）
├── ... module7_mini_project.ipynb
├── module8_machine_learning.ipynb  模块 8、9 的演示讲笔记本（老师带着做）
├── module9_deep_learning.ipynb
├── handouts/                       每讲的讲义 PDF 和同名 .md 源文件，另有一页速查表
├── html/                           已运行版 HTML，在线阅读用
├── make_pdfs.py                    由笔记本重新生成讲义（老师维护用）
└── 老师用的文件：TEACHER_RUNBOOK.md（操作单）、FEEDBACK.md（反馈记录）、
    ITERATION_LOG.md（迭代日志）、CHANGELOG.md（版本记录）、STYLE_GUIDE.md（讲解规矩）、
    CREDITS.md（参考来源）、COMPARISON.md（对标报告）、REPO_PLAN.md、RELEASE_NOTES.md
    许可证：LICENSE（内容）、LICENSE-CODE（代码）
```

## 许可证

本教程采用双许可证：讲解文字、讲义与速查表采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh)（署名—非商业性使用—相同方式共享）——老师和学生可自由使用、改编和分享，但不得用于商业目的，改编版须以相同许可证发布；示例与练习代码采用 MIT 许可证，可自由用于你自己的任何项目。 / The lessons and handouts are licensed under CC BY-NC-SA 4.0 (free for non-commercial teaching and learning, with attribution and share-alike); the code is under the MIT License — use it in your own projects freely.

本教程的讲解文字与示例代码均为原创。参考来源及其许可证核查结果见 `CREDITS.md`。
