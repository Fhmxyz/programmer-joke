import os

LINE = (
    "I asked the senior dev how the legacy module works. "
    "He leaned in and whispered, 'We don't ask questions "
    "about that module anymore.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
