"""Total Confidence, Wrong Meeting."""

import os

LINE = "I asked my AI coworker for a quick summary; it sent 14 bullets, a haiku, and total confidence about the wrong meeting."


def main():
    assert 1 <= len(LINE) <= 120
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
