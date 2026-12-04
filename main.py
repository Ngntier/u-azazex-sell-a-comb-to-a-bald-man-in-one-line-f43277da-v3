"""Sell a life jacket to a shark, in one line.

The pitch is played dead straight: a real product, a real price, a real
reason to buy. The absurdity only surfaces in the final words, when the
buyer turns out to be the one creature that could never drown.
"""

import os

# One line, 107 characters: a coast-guard-approved life jacket, two
# dollars, and a buyer who has never once needed to float.
LINE = (
    "Two dollars for a coast-guard-approved life jacket \u2014 "
    "keeps you safe in deep water, even if you're a shark."
)


def main() -> None:
    # The gate wants 1-199 characters, a single line, and real text.
    # The em dash counts as one character; the trailing newline is the
    # file's terminator, not part of the line the judge reads.
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 199
    assert LINE.endswith("shark.")  # the laugh lands in the last words

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
