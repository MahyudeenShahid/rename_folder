# Batch Rename Files

Usage:

```
python rename_files.py --dir <folder> --base "file" [--start 1] [--padding 2] [--dry-run]
```

Examples:

- Dry-run: `python rename_files.py --dir test_files --base "file" --dry-run`
- Actually rename: `python rename_files.py --dir test_files --base "file"`

Options:

- `--dir`: Target directory
- `--base`: Base name for renamed files
- `--start`: Starting number (default 1)
- `--padding`: Zero-pad numbers
- `--dry-run`: Show actions without renaming
- `--recursive`: Recurse into subdirectories
