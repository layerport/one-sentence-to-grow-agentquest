#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to ``entry.txt`` inside
the output directory (``MAKEFUN_OUTPUT_DIR`` or ``/output``).

The entry is deterministic: standard library only, no network, no
randomness, no clock. Running it twice produces byte-identical output.
"""

import os
from pathlib import Path

# The entry: one sentence, 207 characters, carrying a single idea.
SENTENCE = (
    "Add a Founder's Streak badge that only unlocks after checking in "
    "seven days in a row during a user's first week, so the first badge "
    "mint commits them to a daily habit and turns one mint into seven "
    "check-ins."
)


def main() -> None:
    """Write the sentence to ``entry.txt`` with no trailing newline."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SENTENCE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
