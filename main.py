#!/usr/bin/env python3
"""Write the microwave's best excuse, in one line, to entry.txt.

The program resolves the output folder from its first argument (or
/output), makes sure the folder exists, empties its contents while
keeping the folder itself, then writes the excuse to entry.txt with
no trailing newline and mode 0644.
"""

import os
import shutil
import sys

EXCUSE = "The plate spun for two minutes, the beep sounded, the middle is still cold \u2014 I did my job; the laws of thermodynamics did the rest."


def folder_from(argv):
    """Return the output folder from argv, or /output by default."""
    return argv[1] if len(argv) > 1 else "/output"


def _remove_entry(path):
    """Remove one file, link or directory inside the output folder."""
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)


def clear_contents(folder):
    """Clear everything inside the output folder, keeping the folder."""
    for entry in os.listdir(folder):
        _remove_entry(os.path.join(folder, entry))


def ready(argv):
    """Resolve, create and empty the output folder, then return it."""
    folder = folder_from(argv)
    os.makedirs(folder, exist_ok=True)
    clear_contents(folder)
    return folder


def save_excuse(folder):
    """Write the excuse to entry.txt with no trailing newline."""
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write(EXCUSE)
    os.chmod(path, 0o644)


def main():
    folder = ready(sys.argv)
    save_excuse(folder)


if __name__ == "__main__":
    main()
