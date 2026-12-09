"""A Dog's One-Line Yelp Review: writes the entry text to entry.txt.

The entry is a single-line Yelp-style review written from a dog's
point of view. Bath time gets one star: ten minutes erased three
weeks of park smells, and only the warm towel earns the star back.

Output goes to ``$OUTPUT_DIR/entry.txt`` (default ``/output``) and
falls back to ``./entry.txt`` when that directory cannot be used.
"""

import os

# Kit gate: 1-200 characters, UTF-8, not whitespace-only, one line.
# The limit counts characters, not bytes. Each star symbol (U+2605
# and U+2606) is one character but three bytes in UTF-8, so the
# entry measures 160 characters and 170 bytes; both sit under 200.
MAX_CHARS = 200

ENTRY = (
    "★☆☆☆☆ Bath time: in ten minutes they erased three weeks of perfect "
    "park smells and called me clean like it was a compliment. "
    "The one star is for the warm towel."
)


def validate_entry(entry: str) -> None:
    """Check the entry against the kit gate before anything is written.

    Raises AssertionError when the entry breaks the one-line rule,
    is empty or whitespace-only, or exceeds the character limit.
    The character count uses len(), which counts each star symbol
    as one character even though it takes three UTF-8 bytes.
    """
    assert entry.strip(), "entry must not be empty or whitespace-only"
    assert "\n" not in entry, "entry must stay on a single line"
    assert len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
    )


def write_output(entry: str, output_dir: str) -> str:
    """Write the entry plus a trailing newline, and return the path used.

    Tries ``output_dir/entry.txt`` first. When that directory cannot
    be created or written, falls back to ``./entry.txt`` so the run
    still produces the file instead of failing outright.
    """
    path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        return "entry.txt"


def main() -> None:
    """Validate the entry, then write it to the output directory."""
    validate_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_output(ENTRY, output_dir)


if __name__ == "__main__":
    main()
