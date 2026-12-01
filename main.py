import os

LINE = (
    "Investors, the ToastLadder butters toast from a safe height, "
    "so every slice lands butter-side down \u2014 finally, with total consistency."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
