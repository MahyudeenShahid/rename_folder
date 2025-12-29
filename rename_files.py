 #!/usr/bin/env python3
"""Rename files in a folder to a given base name plus sequential numbers.

Example: python rename_files.py --dir test_files --base "file" --start 1
This will rename files to: "file 1.txt", "file 2.jpg", etc. (preserving extensions)
"""
import argparse
import os
import sys
import re


def parse_args():
    p = argparse.ArgumentParser(description="Batch rename files to a base name + number")
    p.add_argument("--dir", "-d", required=True, help="Target directory containing files to rename")
    p.add_argument("--base", "-b", required=True, help="Base name to use (e.g. 'file')")
    p.add_argument("--start", "-s", type=int, default=1, help="Starting number (default: 1)")
    p.add_argument("--padding", "-p", type=int, default=0, help="Zero-pad numbers to this width (default: 0)")
    p.add_argument("--sep", type=str, default=" ", help="Separator between base and number (default: space)")
    p.add_argument("--dry-run", action="store_true", help="Show what would be renamed without performing changes")
    p.add_argument("--recursive", "-r", action="store_true", help="Recurse into subdirectories")
    return p.parse_args()


def gather_files(dir_path, recursive=False):
    files = []
    if recursive:
        for root, _, filenames in os.walk(dir_path):
            for fn in filenames:
                files.append(os.path.join(root, fn))
    else:
        for fn in sorted(os.listdir(dir_path)):
            full = os.path.join(dir_path, fn)
            if os.path.isfile(full):
                files.append(full)
    return files


def make_new_name(base, sep, index, padding, ext):
    num = str(index).zfill(padding) if padding > 0 else str(index)
    return f"{base}{sep}{num}{ext}"


def rename_files(dir_path, base, start, padding, sep, dry_run, recursive):
    files = gather_files(dir_path, recursive=recursive)
    if not files:
        print("No files found to rename.")
        return


def sanitize_filename(s: str) -> str:
    # Replace characters invalid on Windows: <>:"/\|?*
    s = re.sub(r'[<>:\"/\\|?*]+', '-', s)
    # Strip trailing spaces and dots (Windows disallows these)
    s = s.rstrip(' .')
    return s


def rename_files(dir_path, base, start, padding, sep, dry_run, recursive):
    # sanitize the base name and separator to avoid invalid targets on Windows
    base = sanitize_filename(base)
    sep = sanitize_filename(sep)
    files = gather_files(dir_path, recursive=recursive)
    if not files:
        print("No files found to rename.")
        return

    index = start
    for src in files:
        dirname, filename = os.path.split(src)
        name, ext = os.path.splitext(filename)
        new_filename = make_new_name(base, sep, index, padding, ext)
        # sanitize full filename (preserve extension separately)
        new_name_no_ext, _ = os.path.splitext(new_filename)
        new_name_no_ext = sanitize_filename(new_name_no_ext)
        new_filename = new_name_no_ext + ext
        dst = os.path.join(dirname, new_filename)

        # avoid clobbering existing file names by advancing index if needed
        while os.path.exists(dst):
            index += 1
            new_filename = make_new_name(base, sep, index, padding, ext)
            dst = os.path.join(dirname, new_filename)

        print(f"{filename} -> {new_filename}")
        if not dry_run:
            try:
                os.rename(src, dst)
            except Exception as e:
                print(f"Failed to rename {src}: {e}")
        index += 1


def main():
    args = parse_args()
    dir_path = args.dir
    if not os.path.isdir(dir_path):
        print(f"Directory not found: {dir_path}")
        sys.exit(1)

    rename_files(dir_path, args.base, args.start, args.padding, args.sep, args.dry_run, args.recursive)


if __name__ == "__main__":
    main()
