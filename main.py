"""Best excuse entry."""

import os

ENTRY = (
    "My task app threw confetti, marked it 'Completed,' and issued a "
    "completion certificate, so I believed the deadline had been handled."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
