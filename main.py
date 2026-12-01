"""Cat Hotel Review: One Line, No Mercy — entry 2.

Writes the quality-gated one-line review to /output/entry.txt.
Python 3.13, standard library only. The line is a fixed constant:
it is validated against the gate (UTF-8, single line, 1-159 chars,
no trailing newline) and written byte-for-byte.
"""

import os

LINE = (
    "I asked for a late checkout and got a bath instead. "
    "One star, and I am writing this from inside the suitcase."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> bytes:
    """Check one line against the gate; return its UTF-8 bytes."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    encoded = line.encode("utf-8")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry length {len(line)} outside 1-159")
    return encoded


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    encoded = validate(LINE)

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == encoded, "written bytes differ from the line"
    assert not written.endswith(b"\n"), "entry must have no trailing newline"


if __name__ == "__main__":
    main()
