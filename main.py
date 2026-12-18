"""Write one fridge-at-midnight line to /output/entry.txt.

Home was bluffing: the condiments give the game away.
"""

import os

ENTRY = (
    "Opening the fridge at midnight, I whispered, 'We have food at home,' "
    "then found only condiments \u2014 home had been bluffing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
