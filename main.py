"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Good morning. I hid the last slice of cake for you. "
    "If it's gone, it was me, and I'm sorry, and it was worth it."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, "note must fit the 1-140 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
