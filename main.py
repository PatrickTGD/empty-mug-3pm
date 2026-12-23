import os

LINE = (
    "3:01 PM. I'm empty, you're blinking at a spreadsheet like it owes "
    "you money. Refill me and we'll both pretend this is productivity."
)


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
