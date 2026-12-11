"""Write the chosen letter to /output/entry.txt (stdlib only).

The letter is the sharpest of five candidates written for this bounty:
a short, warm letter to a friend after their first crypto mistake.
It names how the mistake feels, gives ONE honest lesson, and leaves
the friend steadier and willing to keep going.
"""

import os

LETTER = (
    "I heard, and I'm not going to pretend it doesn't sting \u2014 because it does, "
    "and I know, I lost money on my first trade too, money I couldn't afford to lose. "
    "I sat there staring at my phone feeling sick and stupid for hours. "
    "So here's my one honest lesson: don't try to win it back tonight. "
    "That's the trap that turns one mistake into three. "
    "The urge to fix it fast is the mistake talking, not you. "
    "Step away. Let the feeling pass. "
    "The market will still be there next week, and you'll face it with clearer eyes "
    "and a lesson nobody can take from you. "
    "One bad trade doesn't make you a bad investor. "
    "It makes you a beginner who just got their first scar. "
    "Wear it. Keep learning. I'm proud you told me."
)

assert LETTER.strip(), "letter must not be empty"
assert len(LETTER) <= 700, f"letter is {len(LETTER)} chars, over the 700 cap"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    # Read back and verify what was written is exactly the letter.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LETTER, "written entry.txt does not match the letter"
    assert 1 <= len(written) <= 700, "entry.txt outside the 1-700 char gate"
    print(LETTER)
    print(f"\nWrote {len(LETTER)} characters to {path}")


if __name__ == "__main__":
    main()
