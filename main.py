#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single original one-sentence restaurant review of the Moon,
as if the diner has just eaten there, to /output/entry.txt. The entry
is plain UTF-8 text, one sentence, under the 240-character cap.
"""

import os

ENTRY = (
    "I booked in July 1969 and was seated last night, "
    "so three stars: the crater-aged beef was worth the 57-year "
    "wait, the bread was freeze-dried, and if you book now you "
    "might eat before 2083."
)


def main() -> None:
    # Gate mirror: the sealed scorer requires UTF-8 text of 1 to 240
    # characters, not only white space. Fail loudly instead of
    # writing an entry that can never be judged.
    if not (1 <= len(ENTRY) <= 240) or not ENTRY.strip():
        raise SystemExit(f"entry violates the gate: {len(ENTRY)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
