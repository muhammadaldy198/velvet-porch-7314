import os

LINE = (
    "Sorry I'm late, boss: I moved my cat off my shoes yesterday, so today "
    "she sat on both and moved your 9am to noon."
)


def main():
    assert 1 <= len(LINE.encode("utf-8")) <= 159
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "cat" in LINE and "shoes" in LINE and "boss" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
