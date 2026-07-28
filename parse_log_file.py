import os
import sys

LOG_FILE = "app.log"


def check_file_exists(file_path):
    if not os.path.isfile(file_path):
        print(f"Log file does not exist: {file_path}")
        sys.exit(1)

    print(f"Log file found: {file_path}")


def read_log_file(file_path):
    try:
        with open(file_path, "r") as file:
            for line_no, line in enumerate(file, start=1):
                if "error" in line.lower():
                    print(f"Line {line_no}: {line.strip()}")

    except Exception as e:
        print(f"Error reading file: {e}")


check_file_exists(LOG_FILE)
read_log_file(LOG_FILE)
