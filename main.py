import os

LINE = (
    "I knocked Grandpa's dentures into the baptism font at 9:26; "
    "Pastor Lee fished them out with tongs, and now I'm banned from communion."
)


def main():
    # Grader contract: one UTF-8 line of 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
