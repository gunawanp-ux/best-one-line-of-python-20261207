"""Best One Line of Python — entry program.

Writes one line of Python to /output/entry.txt: a quine, a program
that prints its own source code. Run the line itself and it
reproduces itself exactly.
"""

import os

LINE = "s='s=%r;print(s%%s)';print(s%s)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
