#!/usr/bin/env python3
"""Copy scripts/gate-block.md into every SKILL.md between the gate markers.

  python3 scripts/sync_gate.py          # rewrite
  python3 scripts/sync_gate.py --check  # exit 1 if any skill is out of sync (CI)
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- hr-intel:gate:start -->", "<!-- hr-intel:gate:end -->"
BLOCK = (ROOT / "scripts" / "gate-block.md").read_text(encoding="utf-8").strip()
PATTERN = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)


def main(check):
    stale = []
    for skill in sorted((ROOT / "hr-intel" / "skills").glob("*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        if START not in text:
            continue  # skills that never spend (setup) carry no gate
        new = PATTERN.sub(f"{START}\n{BLOCK}\n{END}", text)
        if new != text:
            stale.append(skill.parent.name)
            if not check:
                skill.write_text(new, encoding="utf-8")
    if check and stale:
        print("Gate block out of sync in: " + ", ".join(stale) + ". Run python3 scripts/sync_gate.py")
        return 1
    print(("Checked" if check else "Synced") + " gate block" + (f"; updated {', '.join(stale)}" if stale and not check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
