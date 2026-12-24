import os

LINE = (
    "Sorry I'm late: my cat's asleep across both my shoes, "
    "and the doorbell camera has me whispering 'please' for six minutes."
)


def main():
    assert 1 <= len(LINE) <= 159
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
