#!/usr/bin/env python3
"""Lint hr-intel skills against the Agent Skills spec and this repo's rules. Exit 1 on any problem."""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "hr-intel" / "skills"
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}  # others break claude.ai uploads
LINK = re.compile(r"\]\(([^)#\s]+)\)")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    keys, fields = set(), {}
    for line in m.group(1).splitlines():
        if line and not line.startswith((" ", "\t")) and ":" in line:
            k, v = line.split(":", 1)
            keys.add(k.strip())
            fields[k.strip()] = v.strip()
    return (keys, fields), text[m.end():]


def lint_skill(folder):
    errs = []
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    fm, body = frontmatter(text)
    if fm is None:
        return ["missing YAML frontmatter"]
    keys, f = fm
    if keys - ALLOWED:
        errs.append(f"non-portable frontmatter keys: {sorted(keys - ALLOWED)}")
    name, desc = f.get("name", ""), f.get("description", "")
    if name != folder.name:
        errs.append(f"name '{name}' must equal folder '{folder.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64 or re.search("claude|anthropic", name):
        errs.append("name must be <=64 chars of a-z0-9-, without 'claude'/'anthropic'")
    if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
        errs.append(f"description must be 1-1024 chars without angle brackets (got {len(desc)})")
    if not re.search(r"\bUse (when|on|for)\b", desc):
        errs.append("description should say when to use it ('Use when ...')")
    if len(body.splitlines()) > 500:
        errs.append("SKILL.md body over 500 lines")
    for md in folder.glob("*.md"):
        for target in LINK.findall(md.read_text(encoding="utf-8")):
            if not target.startswith(("http://", "https://", "mailto:")) and not (md.parent / target).exists():
                errs.append(f"{md.name}: broken link {target}")
        if md.name != "SKILL.md" and len(md.read_text(encoding="utf-8").splitlines()) > 100 and "## Contents" not in md.read_text(encoding="utf-8"):
            errs.append(f"{md.name}: over 100 lines needs a '## Contents' section")
    if folder.name != "setting-up-hr-intel" and "<!-- hr-intel:gate:start -->" not in text:
        errs.append("paid skill missing the gate block markers")
    return errs


def main():
    problems = 0
    for folder in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        for e in lint_skill(folder):
            print(f"{folder.name}: {e}")
            problems += 1
    problems += subprocess.call([sys.executable, str(ROOT / "scripts" / "sync_gate.py"), "--check"])
    print("lint: ok" if not problems else f"lint: {problems} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
