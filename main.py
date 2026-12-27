"""One-line entry: the umbrella's excuse for breaking in the rain."""

import os

MAX_CHARS = 200


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
