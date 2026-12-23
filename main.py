import os

LINE = (
    "3:01 PM. I'm empty except for a coffee ring judging your spreadsheet. "
    "Refill me, or we both watch you reread that email six times."
)


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
