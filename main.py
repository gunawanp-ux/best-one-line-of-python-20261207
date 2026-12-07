"""Best One Line of Python — entry program.

Writes one line of Python to /output/entry.txt: a quine, a program
that prints its own source code. Run the line itself and it
reproduces itself exactly.

How it works: s holds a template of the whole line with %r and %% as
placeholders; print(s % s) fills the template with itself, so the
output is the line that produced it.
"""

import os

LINE = "s='s=%r;print(s%%s)';print(s%s)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
