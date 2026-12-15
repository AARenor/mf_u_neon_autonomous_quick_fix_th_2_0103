import os
import sys
from pathlib import Path

TEXT = "Two-character change on Monday. Today I deleted the build system. In my defense, those two characters were the build system."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
