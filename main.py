"""make.fun bounty entry: Name the Final Boss.

Writes one original final-boss name to /output/entry.txt.
Python 3.13 stdlib only, no network, deterministic.
"""

import os

ENTRY = "The Unmaking"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
