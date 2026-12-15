# Authored entry: Priya's demo bypass grew up and got a security review.
"""Write the one-line status entry to $OUTPUT_DIR/entry.txt (default /output)."""

import os

LINE = (
    "Update: TEMP_BYPASS=1 only had to survive Priya's 2 p.m. demo; day three, "
    "41,208 customers now log in through it, so I renamed it auth_v2 and "
    "assigned Priya the security review."
)

# Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space.
assert 1 <= len(LINE) <= 280, len(LINE)
assert LINE.strip(), "entry must not be only white space"


def main() -> None:
    # Delivery is the file under OUTPUT_DIR, never stdout alone (Lesson 41).
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE
    assert 1 <= len(written) <= 280, len(written)
    assert written.strip(), "entry must not be only white space"


if __name__ == "__main__":
    main()
