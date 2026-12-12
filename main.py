"""Write one dog's-eye Yelp review of the person it lives with.

Four stars, not five: the apology to the neighbors costs him one.
"""

import os

REVIEW = (
    "★★★★☆ He apologizes to the neighbors when I bark, then whispers, "
    "'good boy, tell him,' on the stairs. Coward in public, accomplice "
    "at home. Rebooked for life."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(REVIEW)


if __name__ == "__main__":
    main()
