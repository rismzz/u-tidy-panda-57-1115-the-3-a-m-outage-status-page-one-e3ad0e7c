#!/usr/bin/env python3
"""Write one calm 3 a.m. outage status line to entry.txt.

Revised: timestamp up front like a real status page, reassure
first (data safe), soften the outage to "napping unexpectedly",
and close on the database facing firm questions — calm, honest,
and just funny enough for 3 a.m. Deterministic, standard
library only, no network.
"""

import os
from pathlib import Path

LINE = (
    "3:00 a.m. update: some services are napping unexpectedly; your "
    "data is safe, our engineer is awake, and the database faces "
    "firm questions."
)

assert 1 <= len(LINE) <= 140


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters")


if __name__ == "__main__":
    main()
