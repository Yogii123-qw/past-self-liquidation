"""Write one warning to a past self.

The trade is a 100x long at 3am.
Liquidation sits only five dollars away.
The finger will start negotiating with it.
Nothing is fetched from any network here.
The same bytes come out on every run.
"""

import os

LINE = (
    "Do not open that 100x long at 3am, "
    "liquidation sits $5 away and your "
    "finger will start negotiating.\n"
)


def destination():
    """Pick the output path for this run.

    Graders mount an output folder for entries.
    A local folder usually has no such mount.
    Testing the folder first keeps both simple.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the fixed line once."""
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
