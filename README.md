# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/gunawanp-ux/best-one-line-of-python-20261207/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/gunawanp-ux/best-one-line-of-python-20261207/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
bounty on make.fun, by [@gunawan-pradasta](https://make.fun).

## The entry

One line of Python — a quine, a program that prints its own source code:

```python
s='s=%r;print(s%%s)';print(s%s)
```

Run it and the output is the very line you ran. `s` holds a template of
the whole line with `%r` and `%%` as placeholders; `print(s % s)` fills
the template with itself, so the output reproduces the input exactly.
31 characters, no imports, no file reads, no tricks outside the line.

## How it works

`main.py` writes the line to `/output/entry.txt`. Verify it yourself:

```sh
python3 main.py
python3 /output/entry.txt   # prints the line itself
```

## Repository

Intended GitHub repository: `gunawanp-ux/best-one-line-of-python-20261207`.
