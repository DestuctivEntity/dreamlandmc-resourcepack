"""Build pack.zip for GitHub Pages and print its SHA-1.

Run from the repository root:
    python build_pack.py
"""
from pathlib import Path
import hashlib
import zipfile

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "pack.zip"
INCLUDE = ["pack.mcmeta", "pack.png", "assets"]
EXCLUDE_NAMES = {".DS_Store", "Thumbs.db"}


def main() -> None:
    files = []
    for entry in INCLUDE:
        path = ROOT / entry
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            for child in sorted(path.rglob("*")):
                if child.is_file() and child.name not in EXCLUDE_NAMES and not child.name.startswith("."):
                    files.append(child)

    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for file in files:
            zf.write(file, file.relative_to(ROOT).as_posix())

    digest = hashlib.sha1(OUT.read_bytes()).hexdigest()
    print(f"Built {OUT.name} ({OUT.stat().st_size} bytes, {len(files)} files)")
    print(f"SHA-1: {digest}")
    print("Set in server.properties:")
    print("  resource-pack=<GitHub Pages URL>/pack.zip")
    print(f"  resource-pack-sha1={digest}")
    print("  require-resource-pack=true")


if __name__ == "__main__":
    main()
