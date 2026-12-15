"""Generate labs/v6/lab_z3.ipynb and labs/v6/COMMANDS.md (course version 6).

Edit the cells below, then run:  python3 labs/v6/make_labs.py

Gist mode (a standalone copy for students, not tied to the course repository):
    LAB_GIST=<github user>/<gist id> LAB_OUT=<folder> python3 labs/v6/make_labs.py
writes COMMANDS.md and lab_z3.ipynb into <folder>, without Binder: the Colab
button then opens the notebook stored in the gist. Upload the two files to the
gist (same names). Without the gist id yet, use LAB_GIST=USER/GIST_ID.
"""
import json, os
OUT = os.environ.get("LAB_OUT") or os.path.dirname(os.path.abspath(__file__))
GIST = os.environ.get("LAB_GIST")          # "user/id": gist mode
REPO = "NazimKYS/MyCourses"
COLAB = f"https://colab.research.google.com/github/{REPO}/blob/main/labs/v6/lab_z3.ipynb"
BINDER = f"https://mybinder.org/v2/gh/{REPO}/main?labpath=labs%2Fv6%2Flab_z3.ipynb"
if GIST:
    COLAB = f"https://colab.research.google.com/gist/{GIST}/lab_z3.ipynb"
GB = {
    "sqtests": "https://godbolt.org/z/vseo1G561",
    "sqover": "https://godbolt.org/z/9aK7x4815",
    "sqcheck": "https://godbolt.org/z/WWGGecMcn",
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
("md", "# Lab 2: verifying `square`\n\n### Part A (5 min): warm-up on a simple contract"),
("code", """x, y = Ints('x y')
s = Solver()
s.add(x >= 0)             # precondition
s.add(y == x + 10)        # program
s.add(Not(y >= 10))       # negated postcondition
print(s.check())"""),
("md", """1. **Predict**, then run. What does the result mean?
2. Replace the postcondition with `y >= 20`. Predict, run, and read the model.
3. Is this counterexample a bug in the program, or in the specification?

### Part B1: `square` over mathematical integers"""),
("code", """x = Int('x')          # an unbounded integer
r = x * x             # the program
s = Solver()
s.add(Not(r >= 0))    # not Post
print(s.check())"""),
("md", "### Part B2: `square` as a C function: can `x * x` overflow?"),
("code", """INT_MIN, INT_MAX = -2**31, 2**31 - 1
x = Int('x')
s = Solver()
s.add(INT_MIN <= x, x <= INT_MAX)  # x is an int
# violation: x * x leaves the int range
s.add(Or(x * x > INT_MAX, x * x < INT_MIN))
print(s.check(), s.model())"""),
("md", """1. Predict, run, read the model.
2. Find the **smallest** positive `x` that overflows (add constraints; repeat).
3. What does C say the result is for that `x`?

### Part B3: a precondition, and Ariane 5 again"""),
("code", """s = Solver()
s.add(-46340 <= x, x <= 46340)   # Pre
s.add(Or(x * x > INT_MAX,
         x * x < INT_MIN))       # overflow?
print(s.check())"""),
("md", """A proof under a precondition moves an obligation to the caller. Who checks it, and when?

### Part C (fast pairs, or at home): your turn with `avg`

```c
int avg_A(int a, int b) { return (a + b) / 2; }
int avg_B(int a, int b) { return a + (b - a) / 2; }
int avg_C(int a, int b) { long long s = (long long)a + b; return (int)(s / 2); }
```

**Requirement:** for `a <= b`, the result lies between `a` and `b`.

1. For each version, can an intermediate result overflow when `a <= b`? Encode it as in B2, with two inputs.
2. Version C never overflows: which *assumption* does that rely on?
3. On `a = -3`, `b = 0`, A and B give different results. Is one of them wrong?
4. Check your counterexamples on a real machine (Godbolt links below).

A helper to start from:"""),
("code", """INT_MIN, INT_MAX = -2**31, 2**31 - 1
def is_int(e): return And(INT_MIN <= e, e <= INT_MAX)

a, b = Ints('a b')
s = Solver()
s.add(is_int(a), is_int(b), a <= b)   # valid inputs
# your violation here, e.g. for version A: Not(is_int(a + b))

print(s.check())"""),
("md", f"""# C code on Compiler Explorer (godbolt.org)

Open a link, look at the output pane (and the assembly). Nothing to install.

| Example | Link |
|---|---|
| `square` on ordinary tests (then remove the `//` before the last two values) | <{GB['sqtests']}> |
| Is `x + 1 > x` always true? (`-O0`, `-O2`, `-O2 -fwrapv`) | <{GB['xplus1']}> |
| Lab 2: `square` on the solver's inputs (`-fsanitize=undefined`, and `-O2`) | <{GB['sqover']}> |
| Lab 2: can a square be negative? (`-O0`, `-O2`, `-O2 -fwrapv`) | <{GB['sqcheck']}> |
| Lab 2, Part C: three ways to write `avg`, on ordinary tests | <{GB['three']}> |
| Lab 2, Part C: versions A, B, C on the solver's inputs | <{GB['cex']}> |

**Z3 on `square`, both models (Int and BitVec(32)), with the requirements R1 and
R2:** <https://colab.research.google.com/drive/1MkMmhV5XsLPVr2u_sZjYB5KkmGQRqJ5q?usp=sharing>
(read-only: *File > Save a copy in Drive* to run it).
"""),
("md", """# Working on your own machine

```bash
python3 -m pip install z3-solver
python3 -c "import z3; print(z3.get_version_string())"
```

Then copy the Python cells above into a file (for example `lab1.py`) and run `python3 lab1.py`
(add `from z3 import *` at the top)."""),
]

if GIST:  # the gist has no Binder: drop the button and every mention of it
    def no_binder(text):
        text = text.replace("[![Binder](https://mybinder.org/badge_logo.svg)](" + BINDER + ")\n", "")
        text = text.replace("""- **Colab** (recommended): you need a Google account to *run* the cells.
- **Binder**: no account needed. It takes about a minute to start, and the session
  closes after about 10 minutes without activity (your edits are lost: copy them out).""",
            """- **Colab**: you need a Google account to *run* the cells. No account? Use
  Python on your own machine (last section) or, for Lab 1, the Z3 online playground.""")
        text = text.replace("(in Colab or Binder)", "(in Colab)")
        assert "Binder" not in text, text[:80]
        return text
    cells = [(kind, no_binder(text)) for kind, text in cells]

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
json.dump(nb, open(f"{OUT}/lab_z3.ipynb", "w"), indent=1, ensure_ascii=False)

# ---- markdown page --------------------------------------------------------
md = [] if GIST else ["<!-- Generated by labs/v6/make_labs.py (with lab_z3.ipynb): edit the script, not this file. -->\n"]
for kind, text in cells:
    if kind == "md":
        md.append(text.strip() + "\n")
    elif kind == "code":
        src = text.replace("!pip install z3-solver\n", "# In a notebook (Colab, Binder, Jupyter):\n!pip install z3-solver\n")
        if GIST:
            src = src.replace("Colab, Binder, Jupyter", "Colab, Jupyter")
        md.append("```python\n" + src + "\n```\n")
    elif kind == "code-smt":
        md.append("```lisp\n" + text + "\n```\n")
open(f"{OUT}/COMMANDS.md", "w").write("\n".join(md))

