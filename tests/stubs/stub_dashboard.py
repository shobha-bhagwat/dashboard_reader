"""Hand-written fake dashboard data for unit tests only."""

STUB_DOCUMENT = {
    "schema_version": "1.0",
    "title": {"text": "Sales dashboard", "status": "read"},
    "filters": [
        {
            "label": {"text": "Region", "status": "read"},
            "value": {"text": "West", "status": "read"},
        }
    ],
    "kpis": [
        {
            "id": "total-sales",
            "label": {"text": "Total sales", "status": "read"},
            "value": {
                "status": "estimated",
                "value": 12,
                "display": "about $12",
                "unit": "USD",
                "evidence": {"method": "tile geometry"},
                "confidence": "low",
            },
        }
    ],
    "charts": [
        {
            "id": "monthly-sales",
            "title": {"text": "Monthly sales", "status": "read"},
            "chart_type": "bar",
            "x_axis": {
                "label": {"text": "Month", "status": "read"},
                "unit": None,
                "scale": "time",
                "categories": [],
                "ticks": [],
            },
            "y_axis": {
                "label": {"text": "Sales", "status": "read"},
                "unit": "USD",
                "scale": "linear",
                "categories": [],
                "ticks": [],
            },
            "series": [
                {
                    "name": {"text": "Revenue", "status": "read"},
                    "points": [
                        {
                            "x": {"text": "Jan", "status": "read"},
                            "y": {
                                "status": "read",
                                "value": 8,
                                "display": "$8",
                                "unit": "USD",
                                "evidence": {"visible_text": "$8"},
                                "confidence": "high",
                            },
                        },
                        {
                            "x": {"text": "Feb", "status": "read"},
                            "y": {
                                "status": "estimated",
                                "value": 12,
                                "display": "about $12",
                                "unit": "USD",
                                "evidence": {"method": "bar height"},
                                "confidence": "low",
                            },
                        },
                    ],
                }
            ],
        }
    ],
    "warnings": ["One axis label is unclear."],
}
