"""Write one polite rule for a shared office microwave."""

import os

RULE = (
    "With heartfelt thanks: please cover your food, wipe every splatter, "
    "and collect your lunch at the beep. Shared microwave, "
    "unshared mystery smells."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(RULE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(RULE + "\n")


if __name__ == "__main__":
    main()
