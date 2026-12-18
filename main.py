import os

LINE = (
    "At midnight the fridge light is not judgment, "
    "it is a standing ovation for cold leftovers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
