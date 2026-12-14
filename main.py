import os

LINE = (
    'I asked my AI "are you sure?" It apologized and swapped the right '
    "answer for a wrong one — apparently confidence is negotiable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
