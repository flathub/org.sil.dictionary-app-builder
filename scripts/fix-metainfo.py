
#!/usr/bin/env python3
"""Temporarily remove duplicate AppStream launchable entries."""

import re
import sys
from pathlib import Path

for filename in sys.argv[1:]:
    path = Path(filename)
    content = path.read_text(encoding="utf-8")

    # Keep the first launchable entry; remove any subsequent entries.
    count = 0

    def replace_launchable(match):
        nonlocal_count[0] += 1
        return match.group(0) if nonlocal_count[0] == 1 else ""

    nonlocal_count = [0]
    updated = re.sub(
        r"^[ \t]*<launchable\b[^>]*>.*?</launchable>[ \t]*\n?",
        replace_launchable,
        content,
        flags=re.MULTILINE,
    )

    if nonlocal_count[0] > 1:
        path.write_text(updated, encoding="utf-8")
        print(f"{path}: removed {nonlocal_count[0] - 1} duplicate launchable entries")
    elif nonlocal_count[0] == 1:
        print(f"{path}: already has one launchable entry")
    else:
        print(f"{path}: WARNING: no launchable entries found")

