"""One-line entry: Grandma's Funniest One-Liner (make.fun)."""

import os

LINE = 'Grandma says: "I didn\'t survive dial-up internet to take life advice from a boy with a man bun."'


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
