"""Write the instant noodles' one-line Yelp review to the entry file.

The competition gate requires /output/entry.txt to hold UTF-8 text of
1 to 199 characters that is not only white space. OUTPUT_DIR may point
elsewhere for local runs; the grader leaves it unset, so the default
/output directory is used there.
"""

import os

# The review itself: one pack of noodles, rating its owner in Yelp voice.
# Star rating up front, the particular night in the middle (third packet
# this week, 2:47 a.m., eaten from the pot, essay due at nine), and the
# payoff at the end -- the noodles are the only plan he has finished.
LINE = (
    "★☆☆☆☆ Third packet this week, boiled at 2:47 a.m., eaten from the "
    "pot over an essay due at nine. I take three minutes to cook and I'm "
    "still the only plan he's finished. Would not return."
)


def validate(line: str) -> str:
    """Check the line against the competition gate before it is written.

    The sealed scorer accepts UTF-8 text of 1 to 199 characters that is
    not only white space. The entry is also meant to be a single line, so
    any embedded newline is a bug worth failing loudly on here rather
    than shipping an invalid entry. Returns the line unchanged so the
    caller writes exactly what was checked -- no trailing newline is
    added, keeping the character count exactly as validated.
    """
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def output_path() -> str:
    """Return where entry.txt belongs for this run."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
