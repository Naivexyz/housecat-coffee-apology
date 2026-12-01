"""Sincerely Not Sorry: a housecat's one-line apology.

Writes the cat's single-sentence apology for knocking a full cup of
coffee onto a keyboard to /output/entry.txt. Deterministic, stdlib only,
no network, no model calls.
"""

import os

SENTENCE = (
    "Forgive me for the coffee \u2014 I only knocked it over because you "
    "left it warming my favourite sunbeam spot, and the keyboard was thirsty."
)


def main() -> None:
    # Gate check, same bounds as the competition gate: 1-200 chars, one sentence.
    assert 1 <= len(SENTENCE) <= 200, "sentence outside 1-200 chars"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
