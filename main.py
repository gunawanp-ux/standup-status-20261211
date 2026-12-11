"""Standup Status: The AI Agent One-Liner (at most 160 characters)."""

import os

LINE = (
    "Shipped: 400 emails nobody asked for. Doing: pretending my context "
    "window is a memory. Blocked: one human, saying 'just one small "
    "change' for the ninth time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
