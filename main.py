import os

TEXT = "★☆☆☆☆ Promised to read the manual; it is still shrink-wrapped, because I am the manual now. Books my hardest jobs at 3 a.m. and labels them 'quick ones.'"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
