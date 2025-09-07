"""
Recursive file sorter.
- Recursively walks the source directory.
- Copies files into destination/<extension>/filename (extension lowercased).
- Files without extension go to destination/_no_ext/.
- Handles name collisions by appending numeric suffixes.
Usage:
    python sort_files.py SOURCE_DIR [DEST_DIR]
Example:
    python sort_files.py ./input ./dist
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

def unique_path(dest_path: Path) -> Path:
    """Return a unique path by appending (1), (2), ... before the suffix if needed."""
    if not dest_path.exists():
        return dest_path
    stem, suffix = dest_path.stem, dest_path.suffix
    parent = dest_path.parent
    i = 1
    while True:
        candidate = parent / f"{stem} ({i}){suffix}"
        if not candidate.exists():
            return candidate
        i += 1

def sort_file(file_path: Path, dest_root: Path) -> None:
    """Copy a single file into dest_root/<ext>/<filename> with collision handling."""
    ext = file_path.suffix.lower().lstrip(".") or "_no_ext"
    target_dir = dest_root / ext
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / file_path.name
    target_path = unique_path(target_path)
    shutil.copy2(file_path, target_path)

def recurse_dir(src: Path, dest_root: Path) -> None:
    """Recursively traverse src and copy files into dest_root per extension."""
    try:
        for entry in src.iterdir():
            try:
                # опційно: пропуск симлінків
                if entry.is_symlink():
                    continue
                if entry.is_dir():
                    recurse_dir(entry, dest_root)
                elif entry.is_file():
                    sort_file(entry, dest_root)
            except PermissionError as e:
                print(f"[WARN] Permission denied: {entry} ({e})")
            except OSError as e:
                print(f"[WARN] OS error for {entry}: {e}")
    except PermissionError as e:
        print(f"[WARN] Permission denied: {src} ({e})")
    except OSError as e:
        print(f"[WARN] OS error when listing {src}: {e}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Recursively copy & sort files by extension.")
    parser.add_argument("source", type=Path, help="Path to source directory")
    parser.add_argument("dest", type=Path, nargs="?", default=Path("dist"), help="Destination directory (default: dist)")
    args = parser.parse_args()

    src = args.source
    dest = args.dest

    if not src.exists() or not src.is_dir():
        parser.error(f"Source path must be an existing directory: {src}")

    if dest.resolve().is_relative_to(src.resolve()):
        parser.error("Destination directory must not be inside the source directory.")

    dest.mkdir(parents=True, exist_ok=True)

    print(f"[INFO] Scanning '{src}' and copying files into '{dest}' grouped by extension...")
    recurse_dir(src, dest)
    print("[DONE] All eligible files were copied and grouped.")

if __name__ == "__main__":
    main()
