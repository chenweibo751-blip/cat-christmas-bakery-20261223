#!/usr/bin/env python3
"""Write the entry picture to /output/entry.png.

The gate accepts a whole PNG or JPEG of at most 1024x1024 pixels and
1 MiB; the bundled entry.png is a 1024x1024 JPEG-encoded picture.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        out = Path(env)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        out = Path("/output")
    else:
        out = Path("./output")
    out.mkdir(parents=True, exist_ok=True)
    dst = out / "entry.png"
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
