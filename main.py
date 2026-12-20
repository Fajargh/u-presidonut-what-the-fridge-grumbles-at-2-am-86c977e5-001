"""What the Fridge Grumbles at 2 AM — one-line entry.

The door swings open in the dark. The cold has opinions, a memory,
and absolutely no interest in being your midnight therapist.
"""

import os


LINE = (
    "Oh, it's you. The milk expired Tuesday, the leftovers have "
    "unionized, and I am NOT opening a second location in your bedroom."
)


def output_path():
    """Use /output when available (judge), else a local output folder."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def write_entry(line):
    """Write to /output/entry.txt, falling back to ./output locally."""
    try:
        path = output_path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        path = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return path


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 139, f"line is {len(line)} chars, limit is 139"
    path = write_entry(line)
    print(line)
    print(f"({len(line)} chars) -> {path}")


if __name__ == "__main__":
    main()
