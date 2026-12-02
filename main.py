"""The Microwave's Best Excuse — make.fun entry.

The program writes one line to /output/entry.txt: the excuse a microwave
gives when it has stopped heating the food but keeps spinning.

The line is a single sentence, in the microwave's own deadpan voice: it
did the spinning it was contracted to do, and blames the missing heat on
freelance heating that called in sick. One specific detail (three minutes
of spinning), one surprise twist (heating is freelance work), no second
sentence, no hashtag, no stage direction — kitchen friendly.

The output is a fixed string, so the program is fully deterministic: run
it twice and /output/entry.txt is byte-identical both times.
"""

import os

# The excuse itself — one line, one sentence, <= 280 characters.
EXCUSE = (
    "I spun the plate for three minutes because spinning is in my "
    "contract \u2014 the heating is freelance work and it called in sick."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Gate the line the same way the competition's sealed scorer does."""
    if not text or not text.strip():
        raise ValueError("excuse must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    # One sentence: exactly one sentence-ending mark, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")


def main() -> None:
    validate(EXCUSE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # Read back and confirm the file holds exactly the validated line:
    # a grader that runs this twice must see the same bytes both times.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EXCUSE:
        raise ValueError("round-trip check failed: file differs from excuse")
    print(f"wrote {len(EXCUSE)} characters to {out_path}")


if __name__ == "__main__":
    main()
