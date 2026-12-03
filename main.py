"""
Bounty: Write the dotted circle emoji entry
Chosen Emoji: 🫥
"""

import os

# One glyph, nothing else: the gate allows 1-280 chars and the judge
# compares the glyph alone against the field, so no caption is added.
EMOJI = "🫥"


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
