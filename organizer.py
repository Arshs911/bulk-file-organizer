import argparse
import os
import shutil

FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".csv", ".xlsx", ".xls", ".pptx", ".md"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Audio_Video": {".mp3", ".wav", ".aac", ".mp4", ".mkv", ".avi", ".mov"},
    "Code_Scripts": {".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".sh", ".kt", ".java"},
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def organize_folder(target_dir: str, dry_run: bool = False) -> None:
    if not os.path.isdir(target_dir):
        print(f"Error: '{target_dir}' valid folder nahi hai.")
        return

    script_name = os.path.basename(__file__)
    moved_count = 0
    skipped_count = 0

    for item in os.listdir(target_dir):
        item_path = os.path.join(target_dir, item)

        # Subfolders ya khud is script ko skip karo
        if os.path.isdir(item_path) or item == script_name:
            continue

        _, ext = os.path.splitext(item)
        category = get_category(ext)
        dest_folder = os.path.join(target_dir, category)
        dest_path = os.path.join(dest_folder, item)

        # Agar same naam ki file destination mein pehle se hai toh overwrite mat karo
        if os.path.exists(dest_path):
            print(f"Skipped (already exists): {item} -> {category}/")
            skipped_count += 1
            continue

        if dry_run:
            print(f"[DRY RUN] Would move: {item} -> {category}/")
        else:
            os.makedirs(dest_folder, exist_ok=True)
            shutil.move(item_path, dest_path)
            print(f"Moved: {item} -> {category}/")

        moved_count += 1

    print("\n=== Folder Organization Report ===")
    print(f"Target folder  : {os.path.abspath(target_dir)}")
    print(f"Mode           : {'Dry Run (preview only)' if dry_run else 'Live Run'}")
    print(f"Files {'matched' if dry_run else 'moved'}  : {moved_count}")
    print(f"Files skipped  : {skipped_count}\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Automatically sort files in a directory into categorized subfolders."
    )
    parser.add_argument("--folder", required=True, help="Path of the folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    args = parser.parse_args()

    organize_folder(args.folder, dry_run=args.dry_run)


if __name__ == "__main__":
    main()