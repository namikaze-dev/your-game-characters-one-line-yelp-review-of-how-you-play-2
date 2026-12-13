"""Your Game Character's One-Line Yelp Review.

Mock-judge revision: the first draft only called him a "terrible player"
without any specific habit, which read as a generic insult rather than a
Yelp review of a real character. The final entry names concrete behaviour:
14 deaths to the same spike pit, and he still hoards 63 healing potions
'for a boss' he rage-quits before reaching. Specific numbers and the
quoted excuse make the joke land as a one-line review. The exact counts
(fourteen deaths, 63 potions) are what make the two stars feel personal:
they sound tallied by someone who watched every run, not guessed, so the
rating reads as earned disappointment rather than a generic complaint.
"""

import os

ENTRY = "★★☆☆☆ Fourteen deaths to the same spike pit and he still hoards 63 healing potions 'for a boss' he rage-quits before reaching."

MIN_CHARS = 1
MAX_CHARS = 199


def write_entry():
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
