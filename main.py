"""Patting Your Pocket All Morning.

A one-line entry for the Make.fun bounty
"your wallet the day after payday": the wallet tells its side of
payday groceries, emergency Pad Thai, and the flat morning after.
"""

import os

ENTRY = "On payday you tapped me for $138 in groceries promising to cook, then $41 Pad Thai an hour later because unpacking tired you out; today I'm so flat you keep patting your pocket thinking I fell out."


def main():
    assert len(ENTRY) <= 200, "entry must fit the 200-character limit"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
