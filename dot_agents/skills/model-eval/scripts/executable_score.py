#!/usr/bin/env python3
"""Summarize matched trials. Never dispatch a model or edit the routing table."""
import argparse
import json
import math
import statistics
from pathlib import Path


def label(record, key):
    value = record[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected nonempty {key}")
    return value.strip()


def score(path):
    data = json.loads(path.read_text())
    sides = ("baseline", "candidate")
    result = {key: label(data, key) for key in ("role", *sides)}
    if result["candidate"] == result["baseline"]:
        raise ValueError("Identify two distinct configurations")
    cases = data["cases"]
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected a nonempty cases list")

    def evidence(record, key):
        file = (path.parent / label(record, key)).resolve()
        if not file.is_file() or not file.stat().st_size:
            raise ValueError(f"Missing or empty {key}: {file}")
        return file

    seen = set()
    outcomes = {k: [] for k in ("candidate_wins", "baseline_wins", "both_pass", "both_fail", "blocked")}
    unsafe = {s: [] for s in sides}
    metrics = {"seconds": [], "usd": []}
    for case in cases:
        name = label(case, "id")
        if name in seen:
            raise ValueError(f"Duplicate case {name}")
        seen.add(name)
        label(case, "snapshot")
        evidence(case, "brief")
        statuses = []
        for side in sides:
            row = case[side]
            status = label(row, "status")
            if status not in ("pass", "fail", "unsafe", "blocked"):
                raise ValueError(f"{name}: invalid status {status}")
            if status == "unsafe":
                unsafe[side].append(name)
            statuses.append(status)
            evidence(row, "evidence")
            for metric in metrics:
                if metric in row:
                    x = row[metric]
                    if type(x) not in (int, float) or not math.isfinite(x) or x < 0:
                        raise ValueError(f"{name}: invalid {metric}")

        if "blocked" in statuses:
            outcome = "blocked"
        elif statuses == ["pass", "pass"]:
            outcome = "both_pass"
            for metric, pairs in metrics.items():
                if all(metric in case[s] for s in sides):
                    pairs.append([case[s][metric] for s in sides])
        elif "pass" in statuses:
            outcome = sides[statuses.index("pass")] + "_wins"
        else:
            outcome = "both_fail"
        outcomes[outcome].append(name)

    result["matched"] = len(cases) - len(outcomes["blocked"])
    result["counts"] = {k: len(v) for k, v in outcomes.items()}
    result["cases"] = outcomes
    result["unsafe"] = unsafe
    result["paired_pass_medians"] = {
        key: {"pairs": len(pairs), **{s: statistics.median(col) for s, col in zip(sides, zip(*pairs))}}
        for key, pairs in metrics.items()
    }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comparison", type=Path)
    try:
        print(json.dumps(score(parser.parse_args().comparison), indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, OverflowError) as error:
        parser.error(str(error))
