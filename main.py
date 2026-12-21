#!/usr/bin/env python3
"""Write the AI stocks versus Bitcoin one-liner to entry.txt.

Standard library only. The line is embedded exactly as judged:
126 UTF-8 characters, no trailing newline.
"""
import os

TEXT = "AI stocks will beat Bitcoin because every company must now buy intelligence or explain to shareholders why it chose stupidity."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    # Gate check: UTF-8 text, 1 to 180 characters, not only whitespace.
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert TEXT.strip(), "entry text must not be only whitespace"
    out_path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
