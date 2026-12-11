#!/usr/bin/env python3
"""Write the one-line excuse entry."""
import os
import stat
from pathlib import Path

ENTRY = (
    "It works on my machine: my laptop's clock runs 11 minutes slow, "
    "so the login token hadn't expired there yet when the CFO clicked it in production."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    ENTRY.encode("utf-8")

    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        # Probe writability; fall back to ./output when /output is unavailable.
        probe = out_dir / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
    except OSError:
        out_dir = Path("./output")
        out_dir.mkdir(parents=True, exist_ok=True)

    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_file, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(ENTRY)


if __name__ == "__main__":
    main()
