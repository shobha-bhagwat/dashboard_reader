"""Hand-made chart documents for scorer matching unit tests."""


def document(series: list[dict]) -> dict:
    return {
        "schema_version": "1.0",
        "charts": [
            {
                "id": "sales-chart",
                "title": {"text": "Sales chart", "status": "read"},
                "chart_type": "bar",
                "series": series,
            }
        ],
    }


def series(name: str | None, category: str, value: int, status: str = "read") -> dict:
    return {
        "name": {"text": name, "status": "read"} if name else None,
        "points": [
            {
                "x": {"text": category, "status": "read"},
                "y": {
                    "status": status,
                    "value": value,
                    "display": str(value) if status == "read" else f"about {value}",
                    "evidence": (
                        {"visible_text": str(value)}
                        if status == "read"
                        else {"method": "estimated from bar height"}
                    ),
                    "confidence": "high" if status == "read" else "low",
                },
            }
        ],
    }


STUB_KPI_AND_CHART_DOCUMENT = {
    "schema_version": "1.0",
    "kpis": [
        {
            "id": "revenue",
            "label": {"text": "Revenue", "status": "read"},
            "value": {
                "status": "read",
                "value": 125,
                "display": "$125",
                "evidence": {"visible_text": "$125"},
                "confidence": "high",
            },
        }
    ],
    "charts": [
        {
            "id": "sales-chart",
            "title": {"text": "Sales chart", "status": "read"},
            "chart_type": "bar",
            "series": [series("Other name", "North", 42)],
        }
    ],
}


def kpi_document(entries: list[tuple[str, str, str]]) -> dict:
    return {
        "schema_version": "1.0",
        "kpis": [
            {
                "id": f"kpi-{index}",
                "label": {"text": label, "status": "read"},
                "value": {
                    "status": status,
                    "value": index,
                    "display": display,
                    "evidence": (
                        {"visible_text": display}
                        if status == "read"
                        else {"method": "estimated from the printed KPI geometry"}
                    ),
                    "confidence": "high" if status == "read" else "low",
                },
            }
            for index, (label, display, status) in enumerate(entries)
        ],
    }
