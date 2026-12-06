"""One Line Only: Your Cat's Honest Review of You.

Writes a single original cat review (one line, 1-120 characters) to
/output/entry.txt, with no trailing newline. The review rates its
human the way a cat would rate a hotel: punctual food service, a
laptop claimed as a heated bed, doors that stay shut, and a 3am
zoomies policy that has been given a curfew. The em dash counts as
one character, so the line stays inside the 120-character cap.
"""

import os

REVIEW = (
    "Three stars: punctual kibble, a stolen laptop for a bed \u2014 "
    "but the doors stay shut and my 3am zoomies got a curfew."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 120


def gate_failures(text: str) -> list:
    """Return every gate rule the text breaks (empty means it passes).

    Gate (sealed scorer): /output/entry.txt must be UTF-8 text of
    1 to 120 characters, not only white space. The entry itself must
    also be exactly one line, so newlines are rejected here too.
    """
    failures = []
    if not isinstance(text, str):
        return ["not a string"]
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        failures.append(f"length {len(text)} outside {MIN_LEN}-{MAX_LEN}")
    if not text.strip():
        failures.append("only white space")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("not valid UTF-8")
    return failures


def gate_ok(text: str) -> bool:
    """True when the text passes every gate rule."""
    return not gate_failures(text)


def main() -> None:
    failures = gate_failures(REVIEW)
    if failures:
        raise SystemExit("gate failed: " + "; ".join(failures))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
