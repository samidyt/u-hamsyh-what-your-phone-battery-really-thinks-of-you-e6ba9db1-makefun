"""What Your Phone Battery Really Thinks of You Wins - make.fun entry.

Program/v1 harness: the grader runs `python3 -P -s /bot/main.py`
(Python 3.13, standard library only, no network). The program writes
one line to /output/entry.txt. Outside the grader's container,
MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1-200
characters, not only whitespace. The brief is stricter: one short
line, 25 words or fewer, a single sentence, in the voice of a phone
battery down to its last 3% charge. This program enforces the gate
and the brief on its own output and fails loudly instead of handing
in a bad entry.
"""

import os

# The verdict, tightened from the first draft: the whole day in one
# allocation - 97% burned on strangers eating lunch, 3% left for the
# one job that actually matters, getting the owner home. "Genius" is
# the battery's weary sign-off, not praise.
LINE = (
    "You burned 97% watching strangers eat lunch and left me 3% "
    "to get you home, genius."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Gate + brief self-checks.
    chars = len(LINE)
    words = len(LINE.split())
    if not 1 <= chars <= 200:
        raise SystemExit(f"entry is {chars} chars, gate needs 1-200")
    if not LINE.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    if words > 25:
        raise SystemExit(f"entry is {words} words, brief needs 25 or fewer")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("entry must be a single sentence")

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote entry.txt ({chars} chars, {words} words)")


if __name__ == "__main__":
    main()
