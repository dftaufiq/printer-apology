"""The Printer Apology.

Writes one original apology note from an office printer to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no environment secrets.
The line is a fixed string.
"""

LINE = "Sorry about the colour copies, Dave. I have mixed cyan and magenta 214 times. The rainbow is now, legally, brown."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text and text.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
