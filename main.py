"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "hey. it's been a week without water, and even the plastic plant "
    "next to me is drooping out of solidarity."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
