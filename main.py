from pathlib import Path

ENTRY = (
    "Char a halved tomato cut-side down until the edges blacken, then crush it into "
    "the steaming noodle broth for a smoky tang and soft red ribbons between the curls."
)


def main():
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
