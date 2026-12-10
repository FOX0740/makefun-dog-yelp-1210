"""A Dog's One-Line Yelp Review (make.fun mini).

Writes one original, funny Yelp review in a dog's voice to
/output/entry.txt, then self-checks the file byte for byte.

Gate: the file must be UTF-8 text of 1 to 200 characters, not only
white space, and a single line.
"""

import os

REVIEW = (
    "The vacuum cleaner ate my favorite sock, roared like a "
    "thunderstorm, and never once apologized \u2014 one star, "
    "would bark at again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)

    print(REVIEW)

    # Self-check: re-read the file and verify it matches exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()

    assert written == REVIEW, "entry.txt content differs from REVIEW"
    assert 1 <= len(written) <= 200, (
        f"entry must be 1-200 characters, got {len(written)}"
    )
    assert written.strip(), "entry must not be only white space"
    assert "\n" not in written, "entry must stay one line"
    assert "star" in written.lower(), "entry must carry a star rating"
    assert "  " not in written, "entry must not contain double spaces"
    assert written.endswith("."), "entry must end with a full stop"
    assert len(written.encode("utf-8")) <= 200, (
        f"entry must be at most 200 bytes, got "
        f"{len(written.encode('utf-8'))}"
    )


if __name__ == "__main__":
    main()
