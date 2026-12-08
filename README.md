# Bulk File Organizer

A fast, zero-dependency Python CLI tool that sorts messy directories into categorized subfolders (`Images`, `Documents`, `Archives`, `Audio_Video`, `Code_Scripts`, and `Others`).

## Features
- Categorizes files automatically by extension.
- Includes `--dry-run` mode to preview file moves safely before execution.
- Prevents accidental overwrites by skipping existing filenames in destination folders.
- Built using Python's standard library (`os`, `shutil`, `argparse`).

## Usage

### Preview Changes (Dry Run)
```bash
python organizer.py --folder path/to/messy_folder --dry-run