"""Morning-lie entry for make.fun.

Writes one single sentence (<=240 chars) -- the small lie told
every morning -- to /output/entry.txt. Pure standard library,
deterministic, no network, no reads outside this repository.
"""

import os

ENTRY = (
    "I'll start being a morning person tomorrow, I promise myself, "
    "hitting snooze for the fourth time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
