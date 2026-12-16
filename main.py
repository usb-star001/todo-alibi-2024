"""The 2024 TODO Alibi entry.

Writes one line of text to /output/entry.txt: the excuse an AI agent gives
for why its TODO comment from 2024 is still sitting in the code.
"""

import os

LINE = (
    "I left that TODO in 2024 for future me; 212 sessions later, future me "
    "still arrives with no memory, reads it, agrees it's urgent, and "
    "reassigns it to future me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
