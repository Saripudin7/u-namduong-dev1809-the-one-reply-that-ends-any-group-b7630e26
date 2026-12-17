# SPDX-License-Identifier: MIT
"""Write one reply designed to end a heated group chat."""

import os

ENTRY = (
    "Court adjourned. Screenshot saved: loser buys dinner, "
    "winner explains this thread to Mom out loud, from the top."
)


def main() -> None:
    words = ENTRY.split()
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 280, "gate: entry must be 1-280 characters"
    assert len(words) <= 25, "task: reply must be 25 words or fewer"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
