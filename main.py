"""One line from a phone at 3% battery, as it dies."""

import os

LINE = (
    "At 3%, last confession: I spent 41% stalking your ex Maya for you, "
    "9% pretending to update, and your search history dies with me."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out}: {LINE}")


if __name__ == "__main__":
    main()
