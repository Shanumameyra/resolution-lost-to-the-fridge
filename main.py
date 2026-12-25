"""Write one funny line about a New Year's resolution already broken."""

import os

LINE = (
    "I swore I'd stop apologizing to furniture I bump into; by breakfast "
    "I'd apologized to the table, forgiven the chair, and lost to the fridge."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        try:
            with open(fallback, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
