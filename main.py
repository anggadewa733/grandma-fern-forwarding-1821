"""Write the houseplant's one-line farewell to /output/entry.txt.

Competition: one line from a houseplant that has given up (1-160 chars).
The plant Grandma left to Sara has gone 17 days without water, so it
leaves its forwarding address in the fallen leaves — a named heir, a
counted neglect, and a concrete place to find where it went.
"""

import os

ENTRY = "Sara, Grandma left me to you; 17 days, no water — my forwarding address is in the fallen leaves."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
