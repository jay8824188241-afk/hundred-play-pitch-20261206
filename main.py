#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry generator.

Writes a four-line game pitch to /output/entry.txt by default.
The output path can be overridden with the OUTPUT_PATH environment
variable for local verification.
"""

import os
from pathlib import Path

ENTRY = """Name: Gravity Gardeners
Hook: You fling seeds into orbit and watch gravity grow them into bizarre planet-gardens you must harvest before they drift away.
Core loop: In the first 30 seconds you aim, charge, and launch three seeds, bend their paths with a quick gravity pulse, then snip ripe fruit as orbits decay.
Why replay: Every run randomizes planets, gravity wells, and seed mutations, plus a daily seed challenge, so perfect orbits never repeat and one more harvest always feels winnable."""


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    assert len(text.split()) <= 120, "entry exceeds 120 words"
    assert len(text.splitlines()) == 4, "entry must be exactly four lines"
    output.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
