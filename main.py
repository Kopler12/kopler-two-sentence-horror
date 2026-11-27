"""Write the two-sentence horror entry to /output/entry.txt."""

import os

ENTRY = (
    "The new tenants found a Polaroid taped inside the attic door: "
    "their own faces, asleep in a bed they had not yet bought. "
    "On the back, in their own handwriting, it said: 'Don't let us move in.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
