# Python Cheat Sheet (one page · covers Modules 0–7 of the beginner course)

> After a few modules, this one sheet is enough for looking syntax back up. Left side is "what you want to do", right side is "how to write it".

## Basics (Modules 0–1)

| What you want to do | How to write it |
|---|---|
| Show something | `print("text", variable)` |
| A comment (written for people) | `# this is a comment` |
| Store a value | `name = value` (`=` is assignment, not equality) |
| Ask the type | `type(x)` |
| Convert types | `int("15")`, `float("1.5")`, `str(15)` |
| Arithmetic | `+ - * /`, `//` floor division, `%` remainder, `**` power |
| Fit a variable into text | `f"我今年{age}岁"` |
| Control decimal places | `f"{pi:.2f}"` → 3.14; thousands separators `f"{n:,}"` |
| Let the user type something | `name = input("prompt: ")` (you get a string back; convert with `int()` before calculating) |

## Conditions and loops (Module 2)

| What you want to do | How to write it |
|---|---|
| If… then… | `if condition:` / `elif condition:` / `else:` (don't forget the colon and the indentation) |
| Comparisons | `> < >= <=`, `==` tests equality, `!=` not equal |
| Combine conditions | `and` (both), `or` (either), `not` (reverse) |
| Do it once for each | `for x in sequence:` |
| Generate a run of numbers | `range(5)` → 0–4; `range(1, 101)` → 1–100; `range(2, 21, 2)` step 2; `range(10, 0, -1)` counts down |
| Walk through with positions | `for i, x in enumerate(xs):` (i starts at 0) |
| Keep going while a condition holds | `while condition:` (make sure the condition can turn false — avoid an infinite loop 死循环） |
| Leave / skip a round | `break` / `continue` |
| The adding-up pattern | `total = 0` → inside the loop, `total = total + n` |

## Lists and dictionaries (Module 3)

| What you want to do | How to write it |
|---|---|
| Build a list | `xs = [21, 23, 19]` (numbering starts at 0) |
| Take an item / the last one | `xs[0]` / `xs[-1]` |
| Slice | `xs[1:3]` (first included, last excluded) |
| Add one at the end | `xs.append(value)` |
| Insert / delete by value / take out and delete | `xs.insert(1, value)` / `xs.remove(value)` / `xs.pop(0)` |
| Sort | `xs.sort()` changes the original list; `sorted(xs)` returns a new list; `reverse=True` goes large to small |
| Statistics | `len(xs)`, `sum(xs)`, `max(xs)`, `min(xs)` |
| Is it in there | `value in xs` |
| Tuple (can't be changed once built) | `t = (3, 5)`; `x, y = t` unpacks into two variables at once |
| Set (duplicates removed automatically) | `set(xs)` keeps only one of each; `value in s` tests membership |
| Build a dictionary | `d = {"名字": "小宇", "年龄": 15}` |
| Fetch by key (safely) | `d["名字"]`; when unsure, `d.get("key", default)` |
| Walk through a dictionary | `for k, v in d.items():` |
| List comprehension | `[n * n for n in range(5)]` (a loop written short) |

## Functions (Module 4)

| What you want to do | How to write it |
|---|---|
| Define a function | `def name(parameters):` + the indented body |
| Hand a result back | `return value` (unlike `print`: the result can be used further) |
| A default parameter value | `def greet(name, greeting="你好"):` |
| Call a function | `name(argument)` (defining it isn't enough — you have to call it for it to run) |

## Strings and files (Module 5)

| What you want to do | How to write it |
|---|---|
| Trim spaces at both ends | `s.strip()` |
| Upper / lower case | `s.upper()` / `s.lower()` |
| Replace | `s.replace("old", "new")` |
| Cut into a list | `s.split(",")` |
| Glue back into a string | `",".join(list)` |
| Count occurrences | `s.count("word")` |
| The word-counting pattern | `counts[w] = counts.get(w, 0) + 1` |
| What CSV really is | One record per line, columns split by commas; reading a file = split by lines, then split by commas |

## NumPy and Pandas (Modules 6–7)

| What you want to do | How to write it |
|---|---|
| Import (the fixed forms) | `import numpy as np`, `import pandas as pd` |
| Build an array / whole-array arithmetic | `a = np.array([1, 2, 3])`; `a * 2` multiplies every element |
| Array statistics | `a.mean()`, `a.max()`, `a.min()`, `(a > 2).sum()` counts how many |
| Build a table | `df = pd.DataFrame({"column name": [values, ...]})` |
| Look at a table | `df.head()`, `df.describe()` |
| Take one column | `df["column name"]` |
| Filter rows | `df[df["column name"] < 5]` (several conditions: join with `&` and bracket each one) |
| Sort | `df.sort_values("column name")` |
| Add a new column | `df["new column"] = df["column name"] < 50` |
| Group statistics | `df.groupby("group column")["number column"].mean()` |
| Find the row with the largest value | `df.loc[df["column name"].idxmax()]` (`idxmin()` finds the smallest) |

## Error first aid (read the last line first)

| Error type | What it usually means |
|---|---|
| `SyntaxError` | Unpaired quotes, Chinese punctuation, a missing colon |
| `NameError` | A name isn't defined: misspelled, never assigned, or text without quotes |
| `TypeError` | Wrong type: text and a number added directly |
| `IndexError` | A list position out of range (5 items can only use 0–4) |
| `KeyError` | The dictionary has no such key |
| `IndentationError` | Indentation is off: code at the same level must line up on the left |

**Debugging in three steps**: read the last line of the error → narrow down where it is → `print()` the in-between values.
**Asking for help in three steps**: send the failing code cell + the last line of the error + one sentence saying "what I expected, what actually happened".
