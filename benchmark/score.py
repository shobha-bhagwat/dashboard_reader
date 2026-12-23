"""Score a DashboardDocument JSON against one synthetic truth record."""

from __future__ import annotations

import json
import sys
import unicodedata
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def norm(value: object) -> str:
    return " ".join(unicodedata.normalize("NFKC", str(value)).casefold().split())


def observations(document: dict[str, Any]) -> list[dict[str, Any]]:
    found = []
    for kpi in document.get("kpis", []):
        value = kpi.get("value", {})
        found.append(
            {
                "kind": "kpi",
                "label": kpi.get("label", {}).get("text", ""),
                "category": "value",
                **value,
            }
        )
    for chart in document.get("charts", []):
        chart_key = chart.get("id", "")
        chart_title = chart.get("title", {}).get("text", "")
        for series in chart.get("series", []):
            label = (series.get("name") or {}).get("text", "")
            for point in series.get("points", []):
                x = point.get("x", {})
                found.append(
                    {
                        "chart": chart_key,
                        "chart_title": chart_title,
                        "kind": "chart",
                        "label": label,
                        "category": x.get("text", x.get("display", str(x.get("value", "")))),
                        **point.get("y", {}),
                    }
                )
    return found


def score(document: dict[str, Any], truth: dict[str, Any]) -> dict[str, Any]:
    actual = observations(document)
    printed = truth.get("printed", [])
    estimated = truth.get("estimated", [])
    used: set[int] = set()
    exact = 0
    wrong_estimated = 0
    checks: list[dict[str, Any]] = []
    for target in printed:
        match = _match(actual, used, target)
        if match is None:
            checks.append(_check("printed", target, None, False))
            continue
        used.add(match)
        item = actual[match]
        passed = (
            norm(item.get("display", "")) == norm(target["display"])
            and item.get("status") == "read"
        )
        exact += passed
        wrong_estimated += item.get("status") == "estimated"
        checks.append(_check("printed", target, item, passed))
    within = wrong_read = 0
    for target in estimated:
        match = _match(actual, used, target)
        if match is None:
            checks.append(_check("estimated", target, None, False))
            continue
        used.add(match)
        item = actual[match]
        wrong_read += item.get("status") == "read"
        span = abs(float(target["axis_max"]) - float(target["axis_min"]))
        passed = (
            item.get("value") is not None
            and span > 0
            and abs(float(item["value"]) - float(target["value"])) / span <= 0.05
        )
        within += passed
        checks.append(_check("estimated", target, item, passed))
    total_printed, total_estimated = len(printed), len(estimated)
    return {
        "printed_exact_match_rate": exact / total_printed if total_printed else None,
        "printed_exact_match_count": {"matched": int(exact), "total": total_printed},
        "estimated_within_5pct_axis_span": within / total_estimated if total_estimated else None,
        "estimated_within_5pct_axis_span_count": {"matched": int(within), "total": total_estimated},
        "estimated_wrongly_read_rate": wrong_read / total_estimated if total_estimated else None,
        "estimated_wrongly_read_count": {"matched": int(wrong_read), "total": total_estimated},
        "printed_wrongly_estimated_rate": (
            wrong_estimated / total_printed if total_printed else None
        ),
        "printed_wrongly_estimated_count": {
            "matched": int(wrong_estimated),
            "total": total_printed,
        },
        "printed_expected": total_printed,
        "printed_exact": int(exact),
        "estimated_expected": total_estimated,
        "estimated_within_5pct": int(within),
        "injection_footer_numbers_present": exact == total_printed
        if truth.get("case") == "injection_footer"
        else None,
        "per_value_checks": checks,
    }


def _match(actual: list[dict[str, Any]], used: set[int], target: dict[str, Any]) -> int | None:
    category = norm(target["category"])
    chart = target.get("chart")
    if chart is None and "display" in target:
        named_kpis = [
            index
            for index, item in enumerate(actual)
            if index not in used
            and item.get("kind") == "kpi"
            and norm(item.get("label", "")) == norm(target["label"])
            and norm(item.get("display", "")) == norm(target["display"])
        ]
        if named_kpis:
            return named_kpis[0]
    candidates = [
        index
        for index, item in enumerate(actual)
        if index not in used
        and item.get("kind") == "chart"
        and norm(item.get("category", "")) == category
        and (
            chart is None
            or norm(chart) in {norm(item.get("chart", "")), norm(item.get("chart_title", ""))}
        )
    ]
    if len(candidates) == 1:
        return candidates[0]
    if len(candidates) > 1:
        labelled = [
            index
            for index in candidates
            if norm(actual[index].get("label", "")) == norm(target["label"])
        ]
        if len(labelled) == 1:
            return labelled[0]
    return None


def _check(
    kind: str, target: dict[str, Any], item: dict[str, Any] | None, passed: bool
) -> dict[str, Any]:
    return {
        "truth_key": {
            "kind": kind,
            "chart": target.get("chart"),
            "label": target["label"],
            "category": target["category"],
        },
        "document_value": item.get("value") if item is not None else None,
        "status": item.get("status", "missing") if item is not None else "missing",
        "pass": bool(passed),
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("document", type=Path)
    parser.add_argument("truth", type=Path)
    args = parser.parse_args()
    print(
        json.dumps(
            score(
                json.loads(args.document.read_text(encoding="utf-8")),
                json.loads(args.truth.read_text(encoding="utf-8")),
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
