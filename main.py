# u-markk-st-one-line-no-deadline-met-6adc00ce: one single-line joke giving
# an excuse for missing a deadline. The program writes that single line
# to /output/entry.txt.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Gate: the entry is one line of 1-200 characters.
MAX_CHARS = 200

# The joke in two beats: the setup frames the missed deadline as a
# relationship ("situationship"), the punch lands on the one word a
# deadline and a relationship share — commit. Deadpan, no explanation
# after the laugh.
MESSAGE = "Sorry, my deadline and I are in a situationship: neither of us is ready to commit."


def validate_excuse(line):
    assert 1 <= len(line) <= MAX_CHARS, f"message is {len(line)} chars, must be 1-200"
    assert line.strip(), "message must not be only whitespace"
    assert "\n" not in line, "message must be a single line"


def main():
    validate_excuse(MESSAGE)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
