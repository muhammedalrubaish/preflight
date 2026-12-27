#!/usr/bin/env python3
"""Tiny task-duration tracker. Stdlib only.

  python eta.py log "<kind>" <seconds>
  python eta.py estimate "<kind>"

History is stored in a JSONL file (default: ~/.pre-task-brief/history.jsonl,
override with PRE_TASK_BRIEF_LOG).
"""
import json
import os
import statistics
import sys
import time
from pathlib import Path

LOG = Path(os.environ.get("PRE_TASK_BRIEF_LOG", Path.home() / ".pre-task-brief" / "history.jsonl"))


def load(kind):
    if not LOG.exists():
        return []
    rows = []
    for line in LOG.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("kind") == kind:
            rows.append(float(r["seconds"]))
    return rows


def fmt(sec):
    sec = int(round(sec))
    if sec < 90:
        return f"{sec} ثانية"
    if sec < 5400:
        return f"{round(sec / 60)} دقيقة"
    return f"{sec / 3600:.1f} ساعة"


def main(argv):
    if len(argv) < 3 or argv[1] not in ("log", "estimate"):
        print(__doc__)
        return 2
    cmd, kind = argv[1], argv[2]
    if cmd == "log":
        if len(argv) < 4:
            print("usage: eta.py log <kind> <seconds>")
            return 2
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"kind": kind, "seconds": float(argv[3]), "ts": int(time.time())}, ensure_ascii=False) + "\n")
        print("logged")
        return 0
    rows = load(kind)
    if not rows:
        print("no history for this kind yet")
        return 0
    med = statistics.median(rows)
    print(f"runs={len(rows)} median={fmt(med)} range={fmt(min(rows))} - {fmt(max(rows))}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
