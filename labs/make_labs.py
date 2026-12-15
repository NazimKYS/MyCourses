"""Generate labs/lab_z3.ipynb and labs/COMMANDS.md from one list of cells.

Edit the cells below, then run:  python3 labs/make_labs.py
"""
import json, os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "NazimKYS/MyCourses"
COLAB = f"https://colab.research.google.com/github/{REPO}/blob/main/labs/lab_z3.ipynb"
BINDER = f"https://mybinder.org/v2/gh/{REPO}/main?labpath=labs%2Flab_z3.ipynb"
GB = {
    "three": "https://godbolt.org/z/9fveEo7de",
    "xplus1": "https://godbolt.org/z/KfffKxdWd",
    "avg": "https://godbolt.org/z/dEqx9c3be",
    "cex": "https://godbolt.org/z/7xvqf5bvM",
}

# (kind, text): kind is "md" or "code"
cells = [
("md", f"""# From Requirements to Proofs: Z3 labs

Every command and code block used in Lab 1 and Lab 2.
For each task, **write your prediction before you run the cell**.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB})
[![Binder](https://mybinder.org/badge_logo.svg)]({BINDER})

- **Colab** (recommended): you need a Google account to *run* the cells.
- **Binder**: no account needed. It takes about a minute to start, and the session
  closes after about 10 minutes without activity (your edits are lost: copy them out).
"""),
("md", "## Setup\n\nRun this cell first (in Colab or Binder). It installs Z3 and loads it."),
("code", "!pip install z3-solver\nfrom z3 import *\nprint(get_version_string())"),
("md", "# Lab 1: first steps with Z3\n\n### Your first Z3 program"),
("code", """from z3 import *

x = Int('x')            # a symbolic integer
s = Solver()
s.add(x > 10, x < 20)   # constraints (AND)

result = s.check()      # sat, unsat or unknown
if result == sat:
    print("SAT, model:", s.model())
elif result == unsat:
    print("UNSAT: no value satisfies them")
else:
    print("UNKNOWN:", s.reason_unknown())"""),
("md", """### Tasks (25 min): predict, run, explain

1. Run the program. What is the model?
2. Ask for a *different* solution: add a constraint that excludes the first one.
3. Add a constraint that makes the problem UNSAT. What does UNSAT tell you about *all* integers?
4. Is `x * x == 2` satisfiable with `Int('x')`? With `Real('x')`?
5. Use the negation trick to show that `x + 1 > x` is valid over `Int`: which formula do you give to the solver?
6. *Stretch.* Find integers with `x + y == 10` and `x - y == 4`. Then try `x - y == 3`, with `Int` and with `Real`.

Use the cell below (copy the program above into it, then change it), one task at a time."""),
("code", """x = Int('x')
s = Solver()
s.add(x > 10, x < 20)
# your change here

print(s.check())
if s.check() == sat:
    print(s.model())"""),
("md", """### The same first query in SMT-LIB (no installation)

Paste it into the Z3 online playground: <https://microsoft.github.io/z3guide/playground/Freeform%20Editing>"""),
("code-smt", """(declare-const x Int)
(assert (> x 10))
(assert (< x 20))
(check-sat)
(get-model)"""),
("md", "# Lab 2: verifying `avg`\n\n### Part A (5 min): warm-up on a simple contract"),
("code", """x, y = Ints('x y')
s = Solver()
s.add(x >= 0)             # precondition
s.add(y == x + 10)        # program
s.add(Not(y >= 10))       # negated postcondition
print(s.check())"""),
("md", """1. **Predict**, then run. What does the result mean?
2. Replace the postcondition with `y >= 20`. Predict, run, and read the model.
3. Is this counterexample a bug in the program, or in the specification?

### Part B1: `avg` over mathematical integers"""),
("code", """a, b = Ints('a b')    # unbounded integers
r = (a + b) / 2       # Z3: rounds down
s = Solver()
s.add(a <= b)                     # Pre
s.add(Not(And(a <= r, r <= b)))   # not Post
print(s.check())"""),
("md", "### Part B2: `avg` as a C function: can `a + b` overflow?"),
("code", """INT_MIN, INT_MAX = -2**31, 2**31 - 1
a, b = Ints('a b')
s = Solver()
s.add(INT_MIN <= a, a <= INT_MAX)  # a is an int
s.add(INT_MIN <= b, b <= INT_MAX)  # b is an int
s.add(a <= b)                      # Pre
# violation: a + b leaves the int range
s.add(Or(a + b > INT_MAX, a + b < INT_MIN))
print(s.check(), s.model())"""),
("md", """1. Predict, run, read the model.
2. Find an input where `a + b` is too *large* (add a constraint to force Z3 to find one).
3. What does C say the result is for these inputs?"""),
("md", f"""# C code on Compiler Explorer (godbolt.org)

Open a link, look at the output pane (and the assembly). Nothing to install.

| Example | Link |
|---|---|
| Three ways to write `avg`, on ordinary tests | <{GB['three']}> |
| Is `x + 1 > x` always true? (`-O0`, `-O2`, `-O2 -fwrapv`) | <{GB['xplus1']}> |
| Lab 2: `avg` on the solver's counterexample | <{GB['avg']}> |
| Lab 2: versions A, B, C on the solver's inputs, with `-fsanitize=undefined` | <{GB['cex']}> |
"""),
("md", """# Working on your own machine

```bash
python3 -m pip install z3-solver
python3 -c "import z3; print(z3.get_version_string())"
```

Then copy the Python cells above into a file (for example `lab1.py`) and run `python3 lab1.py`
(add `from z3 import *` at the top)."""),
]

# ---- notebook -------------------------------------------------------------
nb_cells = []
for kind, text in cells:
    if kind == "md":
        nb_cells.append({"cell_type": "markdown", "metadata": {},
                         "source": text.splitlines(keepends=True)})
    elif kind == "code":
        nb_cells.append({"cell_type": "code", "metadata": {}, "execution_count": None,
                         "outputs": [], "source": text.splitlines(keepends=True)})
    elif kind == "code-smt":  # not Python: show it as a markdown code block
        nb_cells.append({"cell_type": "markdown", "metadata": {},
                         "source": ("```lisp\n" + text + "\n```").splitlines(keepends=True)})
nb = {"nbformat": 4, "nbformat_minor": 5,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python",
                                  "name": "python3"},
                   "language_info": {"name": "python"},
                   "colab": {"provenance": []}},
      "cells": nb_cells}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"cell-{i:02d}"
json.dump(nb, open(f"{OUT}/labs/lab_z3.ipynb", "w"), indent=1, ensure_ascii=False)

# ---- markdown page --------------------------------------------------------
md = ["<!-- Generated by labs/make_labs.py (with lab_z3.ipynb): edit the script, not this file. -->\n"]
for kind, text in cells:
    if kind == "md":
        md.append(text.strip() + "\n")
    elif kind == "code":
        src = text.replace("!pip install z3-solver\n", "# In a notebook (Colab, Binder, Jupyter):\n!pip install z3-solver\n")
        md.append("```python\n" + src + "\n```\n")
    elif kind == "code-smt":
        md.append("```lisp\n" + text + "\n```\n")
open(f"{OUT}/labs/COMMANDS.md", "w").write("\n".join(md))
