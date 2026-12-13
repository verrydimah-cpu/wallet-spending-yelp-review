"""Write the wallet's one-line Yelp review to entry.txt."""

import os

LINE = (
    "★☆☆☆☆ Declined for gum, approved for a $74 'Focus' candle and Hulu "
    "he forgot in March. I'm not a wallet, I'm the only memory in this "
    "relationship — with a zipper."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
