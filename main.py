"""Deadline excuse runner: stage the line, size it, publish it."""

import json
import os
from pathlib import Path

CEILING = 200


def stage():
    folder = Path(__file__).resolve().parent
    line = (folder / "entry.txt").read_text(encoding="utf-8").strip()
    return line


def size_ok(line):
    return 0 < len(line) <= CEILING and line.strip() != ""


def publish(line):
    spot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    spot.mkdir(parents=True, exist_ok=True)
    target = spot / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return {"spot": str(target), "words": len(line.split())}


if __name__ == "__main__":
    excuse = stage()
    receipt = {"length": len(excuse), "fits": size_ok(excuse)}
    if receipt["fits"]:
        receipt.update(publish(excuse))
    receipt["genre"] = "agent excuse"
    print(json.dumps(receipt))
