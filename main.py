import os

LINE = (
    "I didn't drop your call — I blinked orange, panicked, "
    "and hid on a quieter channel where nobody makes me work."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = " ".join(LINE.split())
    assert "\n" not in text and 1 <= len(text) <= 160
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
