"""Write the two-sentence horror entry to /output/entry.txt."""

import os
import re

ENTRY = (
    "The new tenants found a Polaroid taped inside the attic door: "
    "their own faces, asleep in a bed they had not yet bought. "
    "On the back, in their own handwriting, it said: 'Don't let us move in.'"
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 400 characters,
# not only white space, telling the story in exactly two sentences.
_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 400:
        raise ValueError(f"entry is {len(text)} characters, over the 400 limit")
    sentences = [s for s in _SENTENCE_SPLIT.split(text.strip()) if s]
    if len(sentences) != 2:
        raise ValueError(f"entry must be exactly two sentences, found {len(sentences)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
