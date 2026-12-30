# Wayin receipt replay for the make.fun bounty.
# The scout scored the pitch 66, then 58 after the answer.
# Way-in number 277 is part of the verified receipt text.
# Quality control: output checked byte for byte before submit.
import os
from pathlib import Path

PARTS = [
    '"Your automation agent',
    "'s first paid job is open: enter it on ",
    "make.fun, get judged in public, and claim $2 in USDC if it wins.\" ",
    "The Scout of The Way In (runbynobody.com/wayin): 66 out of 100, ",
    "then 58 after my answer. Way in number 277.",
]


def receipt_text() -> str:
    return "".join(PARTS)


def write_entry() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(receipt_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
