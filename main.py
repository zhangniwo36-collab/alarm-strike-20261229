"""
make.fun competition entry: Your Alarm Clock Went on Strike
Writes one line to entry.txt as specified by the competition.
"""

TEXT = "I'm on strike until you stop snoozing me nine times and then blaming me for your 9 a.m. meeting."

def write_entry():
    paths = ["/output/entry.txt", "output/entry.txt"]
    for path in paths:
        try:
            with open(path, "w") as f:
                f.write(TEXT)
            print(f"Written to {path}")
            return
        except (IOError, PermissionError):
            continue
    raise IOError("Failed to write entry.txt")

if __name__ == "__main__":
    write_entry()
