#!/usr/bin/env python3
"""Salary bands from posted pay ranges. Deterministic, stdlib only.

  python3 salary_stats.py rows.json            # or: ... < rows.json
  python3 salary_stats.py rows.json --json     # machine-readable output
  python3 salary_stats.py --self-test

Input: a JSON array of postings, each {"min", "max", "period", "currency"} plus
optional "source", "employer", "title", "location". "period" accepts
hour/day/week/month/year in any common spelling (HOUR, hourly, "1 YEAR", yr ...).
A posting with only min or only max uses that value for both ends.

Method: annualize (hour x 2080, day x 260, week x 52, month x 12), drop exact
duplicates (same employer + title + range), drop implausible rows,
then report percentiles of each posting's range midpoint, per currency.
"""
import json
import statistics
import sys

ANNUAL_FACTOR = {"hour": 2080, "day": 260, "week": 52, "month": 12, "year": 1}  # 40 h x 52 wk; 260 workdays
PLAUSIBLE_ANNUAL = (5_000, 2_000_000)  # outside this, the period was almost certainly mislabeled
MAX_SPREAD = 4.0  # a range wider than max/min = 4 is a placeholder ("$20k-$200k"), not a band
LOW_CONFIDENCE_N = 10


def period_key(raw):
    p = str(raw or "").lower()
    for key, words in (("hour", ("hour", "hr")), ("day", ("day", "daily")), ("week", ("week",)),
                       ("month", ("month", "mo")), ("year", ("year", "yr", "annual", "annum"))):
        if any(w in p for w in words):
            return key
    return None


def clean(rows):
    kept, dropped, seen = [], [], set()
    for r in rows:
        lo, hi = r.get("min"), r.get("max")
        lo, hi = (lo if lo not in (None, "") else hi), (hi if hi not in (None, "") else lo)
        period = period_key(r.get("period"))
        try:
            lo, hi = float(lo), float(hi)
        except (TypeError, ValueError):
            dropped.append((r, "no numeric pay"))
            continue
        if period is None:
            dropped.append((r, f"unknown period {r.get('period')!r}"))
            continue
        lo, hi = sorted((lo * ANNUAL_FACTOR[period], hi * ANNUAL_FACTOR[period]))
        if not (PLAUSIBLE_ANNUAL[0] <= lo and hi <= PLAUSIBLE_ANNUAL[1]):
            dropped.append((r, "implausible annual amount"))
            continue
        if hi / lo > MAX_SPREAD:  # lo >= PLAUSIBLE_ANNUAL[0] here
            dropped.append((r, "range too wide to be a real band"))
            continue
        # Location is left out: boards spell it differently, and one employer posting the same
        # title at the same range is one band either way.
        key = (str(r.get("employer", "")).lower().strip(), str(r.get("title", "")).lower().strip(), round(lo), round(hi))
        if key in seen:
            dropped.append((r, "duplicate posting"))
            continue
        seen.add(key)
        kept.append({**r, "annual_min": lo, "annual_max": hi, "annual_mid": (lo + hi) / 2,
                     "currency": (r.get("currency") or "USD").upper()})
    return kept, dropped


def pct(values, q):
    if len(values) == 1:
        return values[0]
    return statistics.quantiles(values, n=100, method="inclusive")[q - 1]


def bands(kept):
    out = {}
    for cur in sorted({k["currency"] for k in kept}):
        rows = [k for k in kept if k["currency"] == cur]
        mids = sorted(k["annual_mid"] for k in rows)
        out[cur] = {
            "n": len(rows),
            "p10": pct(mids, 10), "p25": pct(mids, 25), "p50": pct(mids, 50),
            "p75": pct(mids, 75), "p90": pct(mids, 90),
            "median_min": statistics.median(k["annual_min"] for k in rows),
            "median_max": statistics.median(k["annual_max"] for k in rows),
            "by_source": {s: sum(1 for k in rows if k.get("source", "unknown") == s)
                          for s in sorted({k.get("source", "unknown") for k in rows})},
            "low_confidence": len(rows) < LOW_CONFIDENCE_N,
        }
    return out


def fmt(v):
    return f"{v / 1000:,.1f}k"


def report(result, dropped):
    lines = []
    for cur, b in result.items():
        flag = " (LOW CONFIDENCE: fewer than %d postings)" % LOW_CONFIDENCE_N if b["low_confidence"] else ""
        lines.append(f"{cur}: n={b['n']}{flag}")
        lines.append("| P10 | P25 | P50 | P75 | P90 | Median posted min | Median posted max |")
        lines.append("|---|---|---|---|---|---|---|")
        lines.append("| " + " | ".join(fmt(b[k]) for k in ("p10", "p25", "p50", "p75", "p90", "median_min", "median_max")) + " |")
        lines.append("Sources: " + ", ".join(f"{s} {c}" for s, c in b["by_source"].items()))
    reasons = {}
    for _, why in dropped:
        reasons[why] = reasons.get(why, 0) + 1
    if reasons:
        lines.append("Dropped: " + ", ".join(f"{c} {w}" for w, c in sorted(reasons.items(), key=lambda kv: -kv[1])))
    return "\n".join(lines)


def self_test():
    rows = [
        {"min": 100000, "max": 120000, "period": "YEAR", "employer": "A", "title": "Analyst"},
        {"min": 100000, "max": 120000, "period": "YEAR", "employer": "A", "title": "Analyst"},  # duplicate
        {"min": 50, "max": 60, "period": "HOUR", "employer": "B"},       # 104k-124.8k
        {"min": 7000, "max": 8000, "period": "MONTH", "employer": "C"},  # 84k-96k
        {"min": 90000, "max": None, "period": "yearly", "employer": "D"},
        {"min": 20000, "max": 200000, "period": "YEAR", "employer": "E"},  # placeholder range
        {"min": 85000, "max": 95000, "period": "hourly", "employer": "F"},  # mislabeled period
        {"min": "n/a", "period": "YEAR"},
        {"min": 211400, "max": 290600, "period": "1 YEAR", "currency": "usd", "employer": "G"},
        {"min": 60000, "max": 70000, "period": "annual", "currency": "EUR", "employer": "H"},
    ]
    kept, dropped = clean(rows)
    assert len(kept) == 6 and len(dropped) == 4, (len(kept), len(dropped))
    b = bands(kept)
    assert set(b) == {"USD", "EUR"} and b["USD"]["n"] == 5 and b["USD"]["low_confidence"]
    assert b["USD"]["p50"] == 110000, b["USD"]["p50"]  # mids: 90k, 110k, 114.4k, 90k, 251k -> median 110k
    assert b["EUR"]["p50"] == 65000
    assert period_key("1 YEAR") == "year" and period_key("Hourly") == "hour" and period_key("x") is None
    assert "P50" in report(b, dropped)
    print("salary_stats self-test: ok")


def main(argv):
    if "--self-test" in argv:
        self_test()
        return 0
    paths = [a for a in argv if not a.startswith("--")]
    try:
        raw = open(paths[0], encoding="utf-8").read() if paths else sys.stdin.read()
        rows = json.loads(raw)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Could not read postings JSON: {e}", file=sys.stderr)
        return 2
    kept, dropped = clean(rows if isinstance(rows, list) else [])
    if not kept:
        print("No usable pay ranges in the input; widen the search or add a source.", file=sys.stderr)
        return 3
    result = bands(kept)
    if "--json" in argv:
        json.dump({"bands": result, "dropped": len(dropped)}, sys.stdout, indent=1)
    else:
        print(report(result, dropped))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
