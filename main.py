import os

LINE = (
    "I named the report and my resignation draft both FINAL, so our intern "
    "uploaded the resignation at 5 p.m., and the client accepted it."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert LINE.count(".") >= 1 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
