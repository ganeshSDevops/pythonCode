What the interviewer may ask
1. Why use os.walk()?

It recursively traverses all subdirectories.

Example:

/var/log
├── app.log
├── nginx
│   ├── access.log
│   └── error.log
└── apache
    └── httpd.log

os.walk() visits every directory automatically.

2. Why os.path.getmtime()?

It returns the file's last modified time as a Unix timestamp.

Example:

mtime = os.path.getmtime("abc.txt")
print(mtime)

Output:

1753708000.12
3. Why use time.time()?

It returns the current time as a Unix timestamp.

current = time.time()

Then:

age = current - modified_time
4. Why multiply by 24 * 60 * 60?

Because:

1 day = 24 hours
1 hour = 60 minutes
1 minute = 60 seconds

1 day = 86400 seconds

So:

90 × 86400 = 7776000 seconds
5. Why use os.path.join()?

Instead of:

filepath = root + "/" + file

use:

filepath = os.path.join(root, file)

because it works correctly on both Linux (/) and Windows (\).

6. What happens if the file is in use?

os.remove() may raise:

PermissionError
FileNotFoundError
OSError

That's why wrapping it in try/except makes the script more robust.

7. How would you avoid deleting files accidentally?

A common approach is a dry-run mode.

DRY_RUN = True

if file_age > threshold:
    if DRY_RUN:
        print(f"Would delete: {file_path}")
    else:
        os.remove(file_path)

This lets you verify which files would be deleted before actually removing them.
