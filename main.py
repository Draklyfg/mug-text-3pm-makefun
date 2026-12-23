import os

# A deadpan afternoon check-in, written the way a desk note would read.
ENTRY = (
    "your mug here: 3pm, i'm empty, refill please. "
    "you've stared into me twice like the answer's in here. it was coffee."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
