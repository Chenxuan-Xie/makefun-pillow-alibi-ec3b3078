"""The Pillow's Alibi: one funny line (<=160 chars) to /output/entry.txt."""
import os

ENTRY = (
    '"Your Honor, I only offered the cool side. He\'s the one who kept '
    'flipping me like a pancake and hit snooze nine times asking for '
    'one more minute of evidence."'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


# Entry point: write the final line exactly as judged.
if __name__ == "__main__":
    main()
