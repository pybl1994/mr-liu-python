# Python from Zero: Learn by Doing （零基础 Python：边学边做）

Hi, I'm Binghan. I wrote this course for complete beginners. It has 8 modules, one Jupyter Notebook each; open one in the browser and you can start — no software to install first. In each module you read a short explanation, run a few cells of code, then do a few exercises you write yourself.

Downloads and questions live in the GitHub repository: [github.com/pybl1994/mr-liu-python](https://github.com/pybl1994/mr-liu-python). The course is also on my website: [Binghan & Friends](https://pybl1994.github.io/), under Learning Resources → Computing.

## How to start

Three things to remember first. Study on a computer, in Chrome — a phone screen is too small and code cells are awkward on it. Start at Module 0 and go in order; don't skip modules, because later ones assume you've done the earlier ones. The teacher sends one module at a time — that module's `.ipynb` file, plus its handout PDF (optional). Study it, hand it back, get feedback, then the next module arrives. If you have the whole pack anyway, still only open the current module's files.

### Option 1: Google Colab (recommended — nothing to install)

1. Download the `.ipynb` file the teacher sent to your computer. Remember which folder it's in, and don't rename it.
2. Open [Google Colab](https://colab.research.google.com) and sign in with a Google account. If you don't have a Google account, tell the teacher first — don't get stuck here on your own.
3. Click the top-left menu "File → Open notebook", choose the "Upload" tab in the window that pops up, and drag the file in, or click to upload it.
4. Once it's open, save your own copy first: menu "File → Save a copy in Drive". From then on you study in the copy, and your changes save automatically. No copy, and your changes are gone when the page closes. This is the step people miss most easily — don't miss it.
5. Start at the very top cell and work down. Read the text cells; run code cells by clicking the ▶ on the left, or pressing `Shift + Enter`. Don't run cells out of order — later cells use results the earlier ones worked out, and skipping ahead gets you a "variable doesn't exist" error.
6. When you reach a "Try it yourself" exercise, write it yourself first, then run it. Run the self-check cell right after it and you'll know whether it's right: ⏳ means not finished yet, ❌ means not quite — the message says what's missing — and ✅ means passed. Don't read the self-check cell's code first.
7. If the video area at the start of a module still shows placeholder text like "[Video link to be replaced]", skip it and start from the explanations. No need to wait.
8. It's fine to take a break. Note which cell you got to. Next time you open the copy, run again from the top down to that cell, then carry on. After the cloud computer restarts, results worked out earlier are cleared — that's normal, you didn't break anything.
9. Every module ends with a checklist. You don't tick it off in the file; just go through it in your head and confirm "I can do this" for each line. Anything you can't do, write it down for your feedback.

### Option 2: local Jupyter (only when the teacher tells you to)

By default, beginners use Option 1 — don't wrestle with installing things. If the teacher asks you to work locally: install Python 3.10 or newer, run `pip install notebook numpy pandas matplotlib` in a terminal, then run `jupyter notebook` inside the course folder. The browser opens by itself; click an `.ipynb` file and study. When you're done, press `Ctrl + C` in the terminal to stop it. The content is the same as Colab.

### What each module looks like

Every module has the same structure: a video slot (watch first if there's a link, skip it if there isn't), explanations and examples, "Try it yourself", self-checks, common errors, a checklist, and the folded reference answers. Do first, look at the answers after.

Each module takes about 1 to 2 hours. Modules 2, 3, 6 and 7 run longer and can be split across two sittings. If you're stuck for more than 10 minutes, look at that module's "Common errors" first. Still stuck: screenshot the last line of the error and send it to the teacher, saying which module and which exercise you're on.

## What to hand back after each module

Two things, sent to the teacher — WeChat is fine. The next module comes after the teacher has confirmed.

First, the finished notebook file: in Colab, click "File → Download → Download .ipynb" and send the downloaded file to the teacher, name unchanged. If downloading really won't work, send three screenshots instead: the run results of each "Try it yourself" exercise cell, and the self-check cells' ✅ or ❌ results.

Second, the four feedback questions. Copy the template below and fill it in, one short sentence per line:

```
【Module X feedback】
1. Where I got stuck （卡住的地方）: (which cell / which exercise, roughly how long, how I got past it in the end; if nothing, write "didn't get stuck")
2. Time it actually took （实际用时）: (about how many hours and minutes)
3. Words I didn't understand （看不懂的词）: (which term or which sentence; if none, write "none")
4. Exercises done （练习完成情况）: (how many of the "Try it yourself" I did, which one I couldn't finish, whether the self-checks were ✅ or ❌)
```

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

Modules 8 and 9 are demo modules, led by the teacher — you don't write them from scratch, and they don't count among the 8 modules above. Finish the 8 first; in class you just run through these two with the teacher.

## Handouts and the cheat sheet

Every module has a handout with the same content as the notebook, in the `handouts/` folder, named to match the notebook (`module0_hello_python_讲义.pdf` and so on), with a `.md` source file of the same name. There's also a one-page cheat sheet, `handouts/cheatsheet_python_速查表.pdf`, covering the whole course's syntax — print it and keep it beside you. To change a handout yourself, edit the `.md`; or edit the notebook and run `python make_pdfs.py` to regenerate.

## Common questions

**I don't have a Google account, so I can't use Colab. What now?**
Tell the teacher first — don't sit stuck on your own. You can also use Option 2 (local Jupyter); the content is the same.

**The video at the start of a module is still a placeholder. Can I still study?**
Yes. Skip it and start from the explanations. The written explanations are complete on their own; the videos get added later.

**A self-check says ❌. What do I do?**
The message tells you what's missing. Go back to the exercise cell, fix it, and run the self-check again. Still not working: open the reference answers at the end of the module and compare, then close them and rewrite it yourself.

**Can I just copy the reference answers?**
No. Do it yourself first; only open them after you've been stuck for more than 10 minutes. Copying one through means that exercise was never practised.

**Can I skip a module? Start at Module 6, say?**
No. Later modules assume the earlier ones; skipping will have you erroring in strange places.

**What level am I at after the 8 modules?**
You can read and modify simple Python programs, and write small data-handling scripts of your own: read a table, filter it, do statistics, plot it. That's still far from fluent — from there it's about writing more of your own.

**Can I study on my phone?**
Not recommended. Code cells are awkward to work with on a phone; use a computer.

## Where to go after this course

Once the 8 modules are done, pick a direction by interest:

- The data direction (advanced modules): reading real CSV files, data cleaning, more chart types. A deepening of Modules 5 and 7 — wait for the teacher to send the advanced modules.
- Machine learning for beginners: Microsoft's ML-For-Beginners — search GitHub for `microsoft/ML-For-Beginners` (open source, MIT). Each lesson is a handout plus exercises, and it picks up where this course leaves off.
- More practice: Exercism's Python exercises (https://exercism.org/tracks/python) — around 150 exercises with automatic tests, unlocked concept by concept. Use them as extra practice outside this course.
- A research-data project: the planets and weather data in the later examples weren't picked at random. After the course, you can take real data and do a small project with it.

## File list

```
python-tutorial/
├── README.md                       Start here if you're a student
├── module0_hello_python.ipynb      The notebooks for Modules 0 to 7 (open in Colab / Jupyter)
├── ... module7_mini_project.ipynb
├── module8_machine_learning.ipynb  The Module 8 and 9 demo notebooks (teacher-led)
├── module9_deep_learning.ipynb
├── handouts/                       Each module's handout PDF and same-named .md source, plus a one-page cheat sheet
├── html/                           Run versions in HTML, for reading online
├── make_pdfs.py                    Regenerates the handouts from the notebooks (teacher's maintenance tool)
└── The teacher's files: TEACHER_RUNBOOK.md (runbook), FEEDBACK.md (feedback log), ITERATION_LOG.md (iteration log), CHANGELOG.md (version history), STYLE_GUIDE.md (explanation rules), CREDITS.md (sources), COMPARISON.md (benchmarking report), REPO_PLAN.md, RELEASE_NOTES.md
    Licences: LICENSE (content), LICENSE-CODE (code)
```

## Licence

This course is dual-licensed: the explanation text, handouts and cheat sheet are under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (attribution — non-commercial — share-alike) — teachers and students may use, adapt and share them freely, but not for commercial purposes, and adaptations must be released under the same licence; the example and exercise code is under the MIT License and can be used freely in your own projects. / 本教程的讲解文字、讲义与速查表采用 CC BY-NC-SA 4.0；示例与练习代码采用 MIT 许可证。

The explanation text and example code in this course are original. The sources I drew on, and the checks of their licences, are in `CREDITS.md`.
