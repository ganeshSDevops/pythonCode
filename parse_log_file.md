Interview Questions They May Ask
1. Why use line.lower()?

To make the search case-insensitive.

Without:

if "error" in line:

It won't match:

ERROR
Error
eRRoR

With:

if "error" in line.lower():

All of these match.

2. Why use with open()?

with automatically closes the file.

Without:

f = open("app.log")
# read
f.close()

With:

with open("app.log") as f:

The file is closed automatically, even if an exception occurs.

3. Why use strip()?

Suppose the log contains:

ERROR: Database connection failed\n

Without:

print(line)

Output:

ERROR: Database connection failed


With:

print(line.strip())

Output:

ERROR: Database connection failed
4. How can you count the number of errors?
count = 0

with open(file_path) as f:
    for line in f:
        if "error" in line.lower():
            count += 1

print(f"Total errors: {count}")
5. How can you write errors to another file?
with open("errors.log", "w") as out:
    with open("app.log") as inp:
        for line in inp:
            if "error" in line.lower():
                out.write(line)
6. How can you search for multiple keywords?
keywords = ["error", "warning", "critical"]

for line in file:
    if any(word in line.lower() for word in keywords):
        print(line.strip())
7. How can you print only today's errors?

You can compare the timestamp at the beginning of each log line with today's date using the datetime module.
