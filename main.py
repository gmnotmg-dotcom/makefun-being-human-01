import os

ENTRY = (
    "Beautiful world, terrible controls: I need eight hours of charging "
    "daily, my knees make sound effects, and there is still no undo button. "
    "★★★☆☆"
)


def main():
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
