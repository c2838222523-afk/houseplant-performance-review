import os

LINE = (
    "Performance review: you sometimes forget to water me and I do not get "
    "enough sunlight, so please try harder next year."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
