import os

LINE = (
    "Sorry I'm late: at 8:12 the neighbor's toddler locked my keys in her "
    "toy oven; their release cost two crackers and a sticker."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
