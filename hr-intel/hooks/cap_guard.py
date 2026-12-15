#!/usr/bin/env python3
"""Claude Code PreToolUse guard for Apify `call-actor`.

Blocks a run when callOptions.maxTotalChargeUsd or callOptions.maxItems is
missing, or the charge cap is not above 0 and at most the plugin's `max_run_usd`
setting. Both are needed: pay-per-event Actors ignore maxItems, and
pay-per-result Actors ignore maxTotalChargeUsd. It never approves anything: when the
cap is fine it stays silent and normal permissions apply.

Self-test: python3 cap_guard.py --self-test
"""
import json
import os
import sys

DEFAULT_CAP_USD = 5.0  # matches the userConfig default in plugin.json


def configured_cap():
    raw = os.environ.get("CLAUDE_PLUGIN_OPTION_MAX_RUN_USD", "").strip().lstrip("$")
    try:
        cap = float(raw)
        return cap if cap > 0 else DEFAULT_CAP_USD
    except ValueError:
        return DEFAULT_CAP_USD


def decide(event, cap):
    """Return a deny reason, or None to stay silent."""
    if not str(event.get("tool_name", "")).endswith("call-actor"):
        return None
    tool_input = event.get("tool_input") or {}
    options = tool_input.get("callOptions") or {}
    actor = tool_input.get("actor", "this Actor")
    charge = options.get("maxTotalChargeUsd")
    if charge is None or options.get("maxItems") is None:
        return (
            f"hr-intel guard: blocked {actor} because it has no spend cap. "
            "Re-run call-actor with callOptions.maxTotalChargeUsd set to the cap "
            f"you showed the user (at most ${cap:g}) and callOptions.maxItems set to the "
            "max items (pay-per-result Actors ignore maxTotalChargeUsd)."
        )
    try:
        charge = float(charge)
    except (TypeError, ValueError):
        return f"hr-intel guard: maxTotalChargeUsd must be a number, got {charge!r}."
    if not charge > 0:  # also catches NaN
        return f"hr-intel guard: blocked {actor}: maxTotalChargeUsd must be above 0, got {charge!r}."
    if charge > cap:
        return (
            f"hr-intel guard: blocked {actor}: cap ${charge:g} is above the "
            f"configured limit of ${cap:g}. Split the run, shrink the sample, or ask "
            "the user to raise the limit with /plugin configure hr-intel."
        )
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0  # malformed input: no decision, never crash the session
    reason = decide(event, configured_cap())
    if reason:
        json.dump(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            },
            sys.stdout,
        )
    return 0


def self_test():
    call = "mcp__plugin_hr-intel_apify__call-actor"
    assert decide({"tool_name": "mcp__apify__search-actors"}, 5) is None
    assert decide({"tool_name": call, "tool_input": {"actor": "a/b"}}, 5)
    def run(charge, items=50):
        return decide({"tool_name": call, "tool_input": {"callOptions": {"maxTotalChargeUsd": charge, "maxItems": items}}}, 5)
    assert run(0.5) is None and run("0.5") is None
    assert "no spend cap" in run(0.5, items=None)  # pay-per-result Actors ignore the charge cap
    assert "above the" in run(9)
    assert "number" in run("lots")
    assert all("above 0" in run(v) for v in ("nan", -1, 0))
    os.environ["CLAUDE_PLUGIN_OPTION_MAX_RUN_USD"] = "abc"
    assert configured_cap() == DEFAULT_CAP_USD
    os.environ["CLAUDE_PLUGIN_OPTION_MAX_RUN_USD"] = "2.5"
    assert configured_cap() == 2.5
    os.environ["CLAUDE_PLUGIN_OPTION_MAX_RUN_USD"] = " $20 "
    assert configured_cap() == 20
    print("cap_guard self-test: ok")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        sys.exit(main())
