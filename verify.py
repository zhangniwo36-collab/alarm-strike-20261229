import sys

def verify():
    paths = ["output/entry.txt", "/output/entry.txt"]
    content = None

    for path in paths:
        try:
            with open(path, "r") as f:
                content = f.read()
            break
        except FileNotFoundError:
            continue
        except IOError:
            continue

    if content is None:
        print("ERROR: Could not find entry.txt")
        sys.exit(1)

    # Assert it's one line (no newline at the end, or exactly one line)
    lines = content.split("\n")
    if len(lines) > 1:
        print(f"ERROR: Multiple lines found: {len(lines)}")
        sys.exit(1)

    # Assert 1-200 characters
    length = len(content)
    if length < 1 or length > 200:
        print(f"ERROR: Length {length} not in range 1-200")
        sys.exit(1)

    print(f"OK: {length} characters")

if __name__ == "__main__":
    verify()
