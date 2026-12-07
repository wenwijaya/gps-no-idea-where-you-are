"""The GPS Has No Idea Where You Are.

A program/v1 entry: it writes exactly one joke, a single line spoken by a
GPS unit to a driver who is completely lost, to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR when set, /output otherwise).
"""

import os

JOKE = "You have arrived at your destination. You are standing in a cornfield. I have never been prouder of us."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(JOKE + "\n")
    except OSError:
        # The gate needs the file; a missing directory must never crash us.
        try:
            os.makedirs("output", exist_ok=True)
            with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(JOKE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
