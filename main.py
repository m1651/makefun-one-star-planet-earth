#!/usr/bin/env python3
"""Write one funny one-star review of Planet Earth to /output/entry.txt.

Stdlib only, no network. The review is a single line, well under the
160-character gate, so it reads as a genuine one-star review of the planet
rather than a stray joke.
"""

import os

REVIEW = (
    "One star. The views are stunning, but the landlord lets the roof leak, "
    "blames the tenants, and keeps raising the rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
