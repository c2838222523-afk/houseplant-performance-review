import os

LINE = (
    "Exceeds expectations in apologies: watering came in quarterly floods, "
    "light was 'under review,' two yellow leaves were reclassified as "
    "autumn, and your absence logged as remote work. Verdict: PIP."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
