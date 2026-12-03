#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One-Star Earth: An Alien's Verdict"
($2, https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a one-star review of planet Earth filed by a disappointed alien tourist, at most two sentences, judged pairwise on how convincing, specific and funny the alien voice is.
"""

import os
from pathlib import Path

LINE = "One star: the locals queue for hours to stare at a glowing rectangle, then complain the planet is boring. Would not orbit again — the air is free but somehow still sold in bottles."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
