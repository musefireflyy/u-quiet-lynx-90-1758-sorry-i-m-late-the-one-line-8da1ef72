"""Sorry I'm Late: one excuse for a late reply."""

import os

LINE = (
    "Sorry, I read your message, composed a perfect reply in my head, "
    "and then my brain marked the whole task as done."
)


def main():
    # The reply existed; only the sending was purely imaginary.
    # Finisher revision: keep the excuse to one line, exactly as gated.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
