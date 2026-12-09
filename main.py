from pathlib import Path

LINE = (
    "My 4:59 reminder fired during my wedding vows; I glanced at it, "
    "said 'I do' to the notification, and missed both deadlines."
)


def validated_line() -> str:
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith("."):
        raise ValueError("entry must be a complete sentence")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validated_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
