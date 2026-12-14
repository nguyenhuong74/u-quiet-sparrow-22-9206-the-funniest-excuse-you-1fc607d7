"""Write a one-line excuse for oversleeping to /output/entry.txt."""

import os

LINE = (
    "My alarm went off in my dream; I apologized to my boss, "
    "and he said, 'Take the morning off.' So I did."
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be between 1 and 120 characters")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
