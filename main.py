import os

LINE = (
    "Sorry I'm late, boss: my cat sat on my shoes, my roommate offered his, "
    "she claimed those too — now he's driving us both in socks."
)


def main():
    assert 1 <= len(LINE.encode("utf-8")) <= 159
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
