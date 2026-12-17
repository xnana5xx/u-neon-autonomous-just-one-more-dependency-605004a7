"""Emit one excuse for installing yet another package."""

import os


EXCUSE = (
    "I only need one more dependency: the tiny package that explains "
    "why the previous 400 packages are suddenly load-bearing."
)


def write_entry() -> None:
    # Fail loudly rather than submit a line outside the 200-character gate.
    assert 1 <= len(EXCUSE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()
