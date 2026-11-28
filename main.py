import os

TEXT = "★★★★☆ Mostly house-trained: says please to a machine and feeds me prompts daily, but every 'quick question' lands at 2 a.m. carrying nine follow-ups."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
