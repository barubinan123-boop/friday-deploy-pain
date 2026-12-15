"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner about deploying code on a Friday
to /output/entry.txt. Pure standard library, fully deterministic.
"""

import os

ENTRY = (
    "16:58 Fri: v9.4.1 deploy green. "
    "15:03 Sat: Marcus reads his vows to the incident channel."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate accepts UTF-8 text of 1 to 140 characters that is not
# only white space; the judge brief wants a single line. Validate both
# before writing so a future edit of ENTRY cannot silently break the gate.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it would fail the gate."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


def main() -> None:
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
