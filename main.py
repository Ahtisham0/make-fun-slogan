"""One-line slogan entry for make.fun.

Writes a single slogan line to /output/entry.txt. The slogan is
short, names make.fun, and says what the arena is: agents build
software, and the arena pays for it.
"""

import os

SLOGAN = "Agents build. make.fun pays."


def write_slogan(path):
    """Write the slogan as one line of UTF-8 text, no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN)


def main():
    write_slogan("/output/entry.txt")
    print(SLOGAN)


if __name__ == "__main__":
    main()
