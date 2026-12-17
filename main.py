"""Write the one-line cron-job excuse to /output/entry.txt.

Pure standard library only. The line is 102 characters, inside the
140-character cap, and lands its punchline last: the cancellation
form itself only runs once a month.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I put your monthly job on a per-minute plan "
    "\u2014 and the cancellation form only runs once a month."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    if os.environ.get("OUTPUT_PATH"):
        out = Path(os.environ["OUTPUT_PATH"])
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    else:
        out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
