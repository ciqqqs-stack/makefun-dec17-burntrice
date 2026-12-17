"""Emit the burnt-rice rescue entry for this bounty.

Three numbered steps are stored verbatim below. Executing this file
writes them, with a trailing newline, to entry.txt under the directory
named by MAKEFUN_OUTPUT_DIR, or /output when that variable is unset.
"""

import os
from pathlib import Path

ENTRY = "1. Off heat, don't stir. Spoon clean top rice into a wide bowl, leaving 1 cm above the scorch.\n2. Lay plain bread on top, cover 5 minutes to absorb burnt smell, then discard bread.\n3. Fork-fluff, rest uncovered 2 minutes, and serve — no charred bits, no mush."


def main() -> None:
    """Write the three-step rescue to the configured output directory."""
    assert 200 < len(ENTRY) < 500, "burnt-rice entry length drifted"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
