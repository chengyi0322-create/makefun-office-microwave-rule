"""Write one polite rule for a shared office microwave."""

from pathlib import Path

RULE = (
    "With heartfelt thanks: please cover your food, wipe every splatter, "
    "and collect your lunch at the beep. Shared microwave, "
    "unshared mystery smells."
)


def write_rule(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(RULE + "\n", encoding="utf-8")


def main() -> None:
    try:
        write_rule(Path("/output"))
    except OSError:
        write_rule(Path("output"))


if __name__ == "__main__":
    main()
