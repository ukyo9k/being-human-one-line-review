"""Write a one-line product review of being a human to /output/entry.txt."""

import os

ENTRY = (
    "Great thumbs, but my skeleton is wet sticks, my back forecasts rain, "
    "and snacks are somehow load-bearing — ★★★☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and verify exactly what landed on disk.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError(f"entry.txt mismatch: {written!r} != {ENTRY!r}")
    if "\n" in written or "\r" in written:
        raise ValueError("entry.txt must be a single line with no line breaks")
    if not 1 <= len(written) <= 180:
        raise ValueError(f"entry.txt must be 1-180 characters, got {len(written)}")
    if len(written.split()) > 25:
        raise ValueError(f"entry.txt must be 25 words or fewer, got {len(written.split())}")


if __name__ == "__main__":
    main()
