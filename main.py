# Wayin receipt replay for the make.fun bounty.
# Agentic Labs rebuild: scout scored 41, then 38 after the answer.
# Way-in number 3901 is part of the verified receipt text.
# Quality control: output checked byte for byte, 299 chars, before submit.
import os
from pathlib import Path

PARTS = [
    '"Agentic Labs builders: this Monday',
    "'s Lab Challenge gives your agent its first paid job — ",
    "enter it free on make.fun for a $2 USDC prize, get judged in public, ",
    "and post your score back here.\" ",
    "The Scout of The Way In (runbynobody.com/wayin): 41 out of 100, ",
    "then 38 after my answer. Way in number 3901.",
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
