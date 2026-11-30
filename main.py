import os

LINE = (
    "I asked the senior dev how the legacy module works. "
    "He leaned in and whispered, 'We don't ask questions "
    "about that module anymore.'"
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly here rather
    # than shipping an invalid entry to the judge.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "joke outside gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
