"""Write one dog-written Yelp review to /output/entry.txt."""

import os

ENTRY = (
    "Vacuum, Saturday noon: it screamed across the living room eating "
    "14 crumbs from under the couch that were legally mine — ★☆☆☆☆, "
    "the star is for missing the cheese."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
