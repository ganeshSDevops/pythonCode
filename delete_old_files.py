import os
import sys
import time

DIR_PATH = "/var/log"
DAYS = 90


def check_dir_exists(path):
    if not os.path.isdir(path):
        print(f"Directory does not exist: {path}")
        sys.exit(1)
    print(f"Directory exists: {path}")


def delete_old_files(path, days):
    deleted_files = []
    current_time = time.time()
    threshold = days * 24 * 60 * 60

    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                file_age = current_time - os.path.getmtime(file_path)

                if file_age > threshold:
                    os.remove(file_path)
                    deleted_files.append(file_path)

            except PermissionError:
                print(f"Permission denied: {file_path}")

            except FileNotFoundError:
                print(f"File not found: {file_path}")

            except Exception as e:
                print(f"Error deleting {file_path}: {e}")

    return deleted_files


check_dir_exists(DIR_PATH)

deleted = delete_old_files(DIR_PATH, DAYS)

print(f"\nTotal files deleted: {len(deleted)}")

for file in deleted:
    print(file)
