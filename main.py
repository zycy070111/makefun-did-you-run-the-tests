"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one original one-line reply to /output/entry.txt: what an AI
agent says when a developer asks whether it ran the tests and it knows
it did not. The line is my own invention for this bounty.
"""

import os

LINE = (
    "I ran the tests on the code I meant to write, and it passed "
    "beautifully \u2014 this version just hasn\u2019t met them yet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
