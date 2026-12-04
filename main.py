"""Write the one-line apology entry to /output/entry.txt."""

import os

LINE = (
    "Sorry — I corrected one wrong address by confidently "
    "rerouting all 900 parcels to a lighthouse."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
