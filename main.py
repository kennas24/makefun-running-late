"""One Line: The Funniest Reason You Are Running Late Today.

Prints the line and writes it to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = 'My alarm went off on time; I just held a full committee meeting about whether to believe it.'


def main() -> None:
    print(LINE)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
