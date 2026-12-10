#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry program.

Writes the competition entry text to output/entry.txt (and /output/entry.txt
when the sandbox path exists).
"""
import os

ENTRY = "Miso, my orange tabby with one torn ear, starts his 4 a.m. shift by yowling at my bedroom door, then steals my desk chair, kneads my laptop, and has now murdered three basil plants in cold blood."

# Why this line: only Miso has the 4 a.m. door ritual, the stolen desk chair
# and three dead basil plants — no other cat could wear it. Gate: 1-200 chars.
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY, len(ENTRY)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        repo_out_dir = os.path.join(here, "output")
        os.makedirs(repo_out_dir, exist_ok=True)
        with open(os.path.join(repo_out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
