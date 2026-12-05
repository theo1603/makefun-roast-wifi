"""One Line, No Mercy: Roast Your Wi-Fi - make.fun entry.

Writes exactly one line roasting the entrant's own Wi-Fi network and
the way it keeps betraying them: it lies with full bars, dies
mid-sentence, and only recovers after being unplugged and apologised to.
Python 3.13, stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

ROAST = (
    "My Wi-Fi lies with full bars, then dies mid-sentence "
    "\u2014 the only fix is unplugging the router and apologising to a "
    "blinking box."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
