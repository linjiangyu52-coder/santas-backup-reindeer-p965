"""Name Santa's backup reindeer in exactly one line.

The joke: every other reindeer is on the roster. This one exists
because children's letters keep ending with a change of address —
the emergency is never the weather, it is the postscript.
"""

import os

NAME = "Postscript"
ROLE = "Santa's backup reindeer"
TRIGGER = "the letters ending, 'P.S. We moved. Again.'"
MAX_CHARS = 160


def build_line() -> str:
    """Assemble the entry: a name, the role, and why he is needed."""
    return f"Meet {NAME}, {ROLE} — he flies only for {TRIGGER}"


def check(line: str) -> str:
    """Guard the contest rules: one line, within the character cap,
    and unmistakably naming a backup reindeer for Santa."""
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    assert NAME in line and ROLE in line, "entry must name the backup reindeer"
    return line


def write_entry(line: str) -> str:
    """Write the line where the harness reads it, and echo it."""
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    line = check(build_line())
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
