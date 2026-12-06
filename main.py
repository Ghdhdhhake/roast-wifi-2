#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry.

The contest asks for one line, at most 180 characters, roasting the
entrant's own Wi-Fi network and the way it keeps betraying them. The
sealed scorer only accepts 1 to 180 characters, so the assert below
enforces that cap before any file is written.

The roast's angle is specific, not the generic "slow Wi-Fi" complaint
everyone writes: full bars paired with total failure, and the dropout
timed to the good part of the call — a gossip who only knows the
first half of the story. One line, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the Wi-Fi that shows full bars and delivers nothing.
# 177 characters: three under the gate, so the joke keeps its full shape.
ENTRY = "My Wi-Fi has full bars and the confidence of a man who has never once delivered — it drops every call at the good part, like a gossip who only knows the first half of the story."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
