"""Morning-lie entry for make.fun.

Writes one single sentence (<=240 chars) -- the small lie told
every morning -- to /output/entry.txt. Pure standard library,
deterministic, no network, no reads outside this repository.
"""

import os

ENTRY = (
    "Just five more minutes, I tell the alarm, pulling the blanket "
    "over my head while my phone buzzes again on the nightstand."
)


def validate(entry):
    """Gate mirroring the sealed scorer: 1-240 chars, one sentence."""
    if not entry.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(entry) > 240:
        raise ValueError(f"entry is {len(entry)} chars, over the 240 limit")
    terminators = sum(entry.count(c) for c in ".!?")
    if terminators != 1 or not entry.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
