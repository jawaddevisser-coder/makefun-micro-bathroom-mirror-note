#!/usr/bin/env python3
"""Write one bathroom-mirror note to the entry output file."""

import os

# One concrete act of care, one bathroom instruction, one dry punchline:
# specific enough to belong to a real housemate, warm without a slogan.
NOTE = (
    "Saved you the last slice of cake (behind the lettuce). "
    "Brush first — I believe in you, and also in dentists."
)


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append(os.path.join("/output", "entry.txt"))
    script_dir = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(script_dir, "entry.txt"))
    return paths


def main():
    seen = set()
    for path in candidate_paths():
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(NOTE + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
