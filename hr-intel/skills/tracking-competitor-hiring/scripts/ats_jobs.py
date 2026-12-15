#!/usr/bin/env python3
"""Free competitor job snapshots from public ATS job boards (Greenhouse, Lever, Ashby).

No API key and no Apify credits: these boards publish open roles as public JSON.

  python3 ats_jobs.py fetch <company | careers URL> [--out FILE]
  python3 ats_jobs.py diff <old.json> <new.json>
  python3 ats_jobs.py --self-test

`fetch` tries Greenhouse, Lever and Ashby with common board-name variants,
prints a compact summary (totals, departments, locations, pay ranges, newest
roles) and writes the full normalized snapshot to --out
(default: hr-intel-data/competitors/<board>-<YYYY-MM-DD>.json).
Exit code 3 means no public board was found; fall back to an Apify Actor.
"""
import collections
import datetime as dt
import gzip
import json
import os
import re
import sys
import urllib.error
import urllib.request

TIMEOUT_S = 120  # big Ashby boards with pay data have taken 46 s to serve


class Unreachable(Exception):
    """The board host timed out or failed, so we cannot tell whether the board exists."""
USER_AGENT = "hr-intel (+https://github.com/yel-hadd/hr-intel)"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            body = resp.read()
            if resp.headers.get("Content-Encoding") == "gzip":
                body = gzip.decompress(body)
            return json.loads(body)
    except urllib.error.HTTPError as e:
        if e.code in (400, 404, 410):
            return None  # no such board
        raise Unreachable(f"{url}: HTTP {e.code}") from e
    except json.JSONDecodeError:
        return None
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise Unreachable(f"{url}: {e}") from e


ATS_URL = re.compile(r"(eu\.)?(greenhouse\.io|lever\.co|ashbyhq\.com)/(?:embed/job_board\?for=|v1/boards/|v0/postings/|posting-api/job-board/)?([A-Za-z0-9_.-]+)")


def slug_variants(name_or_url):
    """'https://boards.greenhouse.io/hubspotjobs' -> [('greenhouse','hubspotjobs')]; 'Hub Spot' -> guesses."""
    s = name_or_url.strip()
    m = ATS_URL.search(s)
    if m:
        ats = {"greenhouse.io": "greenhouse", "lever.co": "lever", "ashbyhq.com": "ashby"}[m.group(2)]
        # Companies switch ATS and leave old links around: try the same board name on the others too.
        others = [(o, m.group(3)) for o in ("greenhouse", "lever", "ashby") if o != ats]
        return [(ats + ("-eu" if m.group(1) else ""), m.group(3))] + others
    host = re.sub(r"https?://", "", s).split("/")[0].lower()
    # careers.acme.com and jobs.acme.com name the company in the second label
    base = re.sub(r"^(www|careers|jobs|apply|join|work)\.(?=[^.]+\.)", "", host).split(".")[0]
    compact = re.sub(r"[^a-z0-9]", "", base)
    dashed = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    names = list(dict.fromkeys([compact, dashed, compact + "jobs", compact + "careers", compact + "hq"]))
    return [(ats, n) for n in names for ats in ("greenhouse", "lever", "ashby")]


def norm_greenhouse(board, host="boards-api.greenhouse.io"):
    data = get_json(f"https://{host}/v1/boards/{board}/departments")
    if not data or "departments" not in data:
        return None
    jobs = {}
    for dep in data["departments"]:
        for j in dep.get("jobs", []):
            jobs.setdefault(str(j["id"]), {
                "id": str(j["id"]), "title": j.get("title", ""), "department": dep.get("name") or "Unassigned",
                "location": (j.get("location") or {}).get("name", ""), "remote": None,
                "url": j.get("absolute_url", ""), "published": j.get("first_published") or j.get("updated_at"),
                "pay": None,
            })
    return list(jobs.values())


def norm_lever(board, host="api.lever.co"):
    data = get_json(f"https://{host}/v0/postings/{board}?mode=json")
    if not isinstance(data, list) or not data:
        return None
    out = []
    for j in data:
        cat = j.get("categories") or {}
        sr = j.get("salaryRange") or {}
        pay = None
        if sr.get("min") or sr.get("max"):
            pay = {"min": sr.get("min"), "max": sr.get("max"), "currency": sr.get("currency"), "interval": sr.get("interval")}
        created = j.get("createdAt")
        out.append({
            "id": j.get("id", ""), "title": j.get("text", ""), "department": cat.get("department") or cat.get("team") or "Unassigned",
            "location": cat.get("location", ""), "remote": (j.get("workplaceType") == "remote") or None,
            "url": j.get("hostedUrl", ""),
            "published": dt.datetime.fromtimestamp(created / 1000, dt.timezone.utc).isoformat() if created else None,
            "pay": pay,
        })
    return out


def norm_ashby(board):
    data = get_json(f"https://api.ashbyhq.com/posting-api/job-board/{board}?includeCompensation=true")
    if not data or not data.get("jobs"):
        return None
    out = []
    for j in data["jobs"]:
        if j.get("isListed") is False:
            continue
        pay = None
        for tier in ((j.get("compensation") or {}).get("compensationTiers") or [])[:1]:
            for c in tier.get("components") or []:
                if c.get("compensationType") == "Salary":
                    pay = {"min": c.get("minValue"), "max": c.get("maxValue"), "currency": c.get("currencyCode"), "interval": c.get("interval")}
        out.append({
            "id": j.get("id", ""), "title": j.get("title", ""), "department": next((d for d in (j.get("department"), j.get("team")) if d and d != "All Departments"), "Unassigned"),
            "location": j.get("location", ""), "remote": j.get("isRemote"), "url": j.get("jobUrl", ""),
            "published": j.get("publishedAt"), "pay": pay,
        })
    return out


FETCHERS = {"greenhouse": norm_greenhouse, "lever": norm_lever, "ashby": norm_ashby,
            # EU-hosted boards (job-boards.eu.greenhouse.io, jobs.eu.lever.co) live on separate APIs
            "greenhouse-eu": lambda b: norm_greenhouse(b, "boards-api.eu.greenhouse.io"),
            "lever-eu": lambda b: norm_lever(b, "api.eu.lever.co")}


def fetch(target):
    for i, (ats, board) in enumerate(slug_variants(target)):
        try:
            jobs = FETCHERS[ats](board)
        except Unreachable:
            if i == 0 and ATS_URL.search(target):
                raise  # never swap a named board that timed out for a same-named board elsewhere
            continue
        if jobs:
            return {"ats": ats, "board": board, "fetched_at": dt.date.today().isoformat(), "jobs": jobs}
    return None


def summarize(snap, top=12):
    jobs = snap["jobs"]
    deps = collections.Counter(j["department"] for j in jobs)
    locs = collections.Counter(j["location"] or "Unspecified" for j in jobs)
    paid = [j for j in jobs if j.get("pay")]
    newest = sorted((j for j in jobs if j.get("published")), key=lambda j: j["published"], reverse=True)[:10]
    lines = [f"{snap['board']} ({snap['ats']}), {snap['fetched_at']}: {len(jobs)} open roles, {len(paid)} with posted pay"]
    lines.append("Departments: " + "; ".join(f"{k} {v}" for k, v in deps.most_common(top)))
    lines.append("Locations: " + "; ".join(f"{k} {v}" for k, v in locs.most_common(top)))
    if any(j.get("remote") for j in jobs):
        lines.append(f"Remote-eligible per board: {sum(1 for j in jobs if j.get('remote'))}")
    for j in paid[:top]:
        p = j["pay"]
        lines.append(f"Pay: {j['title']} | {j['location']} | {p.get('min')}-{p.get('max')} {p.get('currency') or ''} {p.get('interval') or ''}".rstrip())
    lines.append("Newest: " + "; ".join(f"{j['title']} ({(j['published'] or '')[:10]})" for j in newest))
    return "\n".join(lines)


def diff(old, new):
    o = {j["id"]: j for j in old["jobs"]}
    n = {j["id"]: j for j in new["jobs"]}
    added = [n[k] for k in n.keys() - o.keys()]
    removed = [o[k] for k in o.keys() - n.keys()]
    dep_old = collections.Counter(j["department"] for j in old["jobs"])
    dep_new = collections.Counter(j["department"] for j in new["jobs"])
    moves = {d: dep_new[d] - dep_old[d] for d in dep_old.keys() | dep_new.keys() if dep_new[d] != dep_old[d]}
    return {"from": old["fetched_at"], "to": new["fetched_at"], "total_before": len(o), "total_after": len(n),
            "added": added, "removed": removed, "department_change": dict(sorted(moves.items(), key=lambda kv: -abs(kv[1])))}


def print_diff(d):
    print(f"{d['from']} -> {d['to']}: {d['total_before']} -> {d['total_after']} roles "
          f"(+{len(d['added'])} opened, -{len(d['removed'])} closed)")
    if d["department_change"]:
        print("By department: " + "; ".join(f"{k} {v:+d}" for k, v in d["department_change"].items()))
    for label, rows in (("Opened", d["added"]), ("Closed", d["removed"])):
        for j in rows[:25]:
            print(f"{label}: {j['title']} | {j['department']} | {j['location']}")


def self_test():
    assert slug_variants("https://job-boards.greenhouse.io/hubspotjobs")[0] == ("greenhouse", "hubspotjobs")
    assert slug_variants("https://jobs.lever.co/plaid") == [("lever", "plaid"), ("greenhouse", "plaid"), ("ashby", "plaid")]
    assert ("lever", "acme-corp") in slug_variants("Acme Corp")
    assert slug_variants("https://careers.hubspot.com")[0] == ("greenhouse", "hubspot")
    assert slug_variants("https://jobs.netflix.com/search")[0] == ("greenhouse", "netflix")
    assert slug_variants("https://jobs.com")[0] == ("greenhouse", "jobs")  # bare domain is the company
    assert slug_variants("https://jobs.eu.lever.co/acme")[:2] == [("lever-eu", "acme"), ("greenhouse", "acme")]
    assert slug_variants("https://job-boards.eu.greenhouse.io/acme")[0] == ("greenhouse-eu", "acme")
    a = {"fetched_at": "2026-01-01", "jobs": [{"id": "1", "title": "A", "department": "Eng", "location": "X"},
                                              {"id": "2", "title": "B", "department": "Sales", "location": "Y"}]}
    b = {"fetched_at": "2026-02-01", "jobs": [{"id": "2", "title": "B", "department": "Sales", "location": "Y"},
                                              {"id": "3", "title": "C", "department": "Eng", "location": "X"},
                                              {"id": "4", "title": "D", "department": "Eng", "location": "X"}]}
    d = diff(a, b)
    assert [j["id"] for j in d["added"]] and len(d["added"]) == 2 and d["removed"][0]["id"] == "1"
    assert d["department_change"] == {"Eng": 1}
    snap = {"ats": "lever", "board": "t", "fetched_at": "2026-02-01", "jobs": b["jobs"]}
    assert "3 open roles" in summarize(snap)
    saved = dict(FETCHERS)
    def slow(board):
        raise Unreachable("timeout")
    try:
        FETCHERS.update(ashby=slow, lever=lambda b: [{"id": "x"}], greenhouse=lambda b: None)
        try:
            fetch("https://jobs.ashbyhq.com/ramp")
            raise AssertionError("a timed-out named board must not fall back to another company's board")
        except Unreachable:
            pass
        FETCHERS.update(ashby=lambda b: None)
        assert fetch("https://jobs.ashbyhq.com/plaid")["ats"] == "lever"  # moved ATS: fallback is fine
    finally:
        FETCHERS.update(saved)
    # Parsers, on trimmed real payload shapes
    fixtures = {
        "greenhouse": {"departments": [
            {"name": "Eng", "jobs": [{"id": 1, "title": "SWE", "location": {"name": "NYC"}, "absolute_url": "u",
                                      "first_published": "2026-11-01T00:00:00-05:00"}]},
            {"name": None, "jobs": [{"id": 1, "title": "SWE"}]}]},  # same job under two departments
        "lever": [{"id": "a", "text": "AE", "categories": {"team": "Sales", "location": "Berlin"}, "workplaceType": "remote",
                   "hostedUrl": "u", "createdAt": 1767225600000,
                   "salaryRange": {"min": 50000, "max": 60000, "currency": "EUR", "interval": "per-year-salary"}}],
        "ashby": {"jobs": [
            {"id": "x", "title": "PM", "department": "All Departments", "team": "Product", "location": "Remote",
             "isRemote": True, "jobUrl": "u", "publishedAt": "2026-11-02T00:00:00Z", "compensation": {"compensationTiers": [
                 {"components": [{"compensationType": "Salary", "minValue": 100000, "maxValue": 120000,
                                  "currencyCode": "USD", "interval": "1 YEAR"}]}]}},
            {"id": "hidden", "title": "Unlisted", "isListed": False}]},
    }
    urls, real_get = [], globals()["get_json"]
    def fake_get(url):
        urls.append(url)
        return fixtures[next(k for k in fixtures if k in url)]
    try:
        globals()["get_json"] = fake_get
        gh = norm_greenhouse("b")
        assert len(gh) == 1 and gh[0]["department"] == "Eng" and gh[0]["location"] == "NYC", gh
        lv = norm_lever("b")[0]
        assert lv["department"] == "Sales" and lv["remote"] and lv["published"].startswith("2026-01-01"), lv
        assert lv["pay"] == {"min": 50000, "max": 60000, "currency": "EUR", "interval": "per-year-salary"}
        ash = norm_ashby("b")
        assert len(ash) == 1 and ash[0]["department"] == "Product" and ash[0]["pay"]["min"] == 100000, ash
        FETCHERS["lever-eu"]("b")
        assert urls[-1].startswith("https://api.eu.lever.co/"), urls[-1]
    finally:
        globals()["get_json"] = real_get
    print("ats_jobs self-test: ok")


def main(argv):
    if argv[:1] == ["--self-test"]:
        self_test()
        return 0
    if len(argv) >= 2 and argv[0] == "fetch":
        if argv[-1] == "--out":
            print("--out needs a file path.", file=sys.stderr)
            return 2
        try:
            snap = fetch(argv[1])
        except Unreachable as e:
            print(f"The board did not answer ({e}). Try again in a minute; do not guess another board.", file=sys.stderr)
            return 4
        if not snap:
            print(f"No public Greenhouse, Lever or Ashby board found for {argv[1]!r}. "
                  "Pass the careers-page URL, or use an Apify Actor (see reference.md).", file=sys.stderr)
            return 3
        out = argv[argv.index("--out") + 1] if "--out" in argv else os.path.join(
            "hr-intel-data", "competitors", f"{snap['board']}-{snap['fetched_at']}.json")
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(snap, f, indent=1)
        asked = slug_variants(argv[1])[0][0]
        if ATS_URL.search(argv[1]) and snap["ats"] != asked:
            print(f"WARNING: no board at the {asked} URL; found {snap['ats']} board '{snap['board']}' instead. "
                  "Check the roles and locations belong to the same company before using it.")
        print(summarize(snap))
        print(f"Snapshot saved: {out}")
        return 0
    if len(argv) == 3 and argv[0] == "diff":
        try:
            with open(argv[1], encoding="utf-8") as f1, open(argv[2], encoding="utf-8") as f2:
                old, new = json.load(f1), json.load(f2)
        except (OSError, json.JSONDecodeError) as e:
            print(f"Could not read snapshot: {e}", file=sys.stderr)
            return 2
        print_diff(diff(old, new))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
