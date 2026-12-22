"""Hand-written fake for absent stacked-bar series names and visible line names."""

STUB_SERIES_NAMES = {
    "schema_version": "1.0",
    "title": {"text": "Sales", "status": "read"},
    "charts": [
        {
            "id": "stacked-sales",
            "title": {"text": "Sales by region", "status": "read"},
            "chart_type": "bar",
            "series": [
                {
                    "points": [
                        {
                            "x": {"text": "North", "status": "read"},
                            "y": {
                                "status": "read",
                                "value": 10,
                                "display": "10",
                                "evidence": {"visible_text": "10"},
                                "confidence": "high",
                            },
                        }
                    ]
                },
                {
                    "points": [
                        {
                            "x": {"text": "North", "status": "read"},
                            "y": {
                                "status": "read",
                                "value": 20,
                                "display": "20",
                                "evidence": {"visible_text": "20"},
                                "confidence": "high",
                            },
                        }
                    ]
                },
            ],
        },
        {
            "id": "sales-trend",
            "title": {"text": "Sales trend", "status": "read"},
            "chart_type": "line",
            "series": [
                {"name": {"text": "Actual", "status": "read"}, "points": []},
                {"name": {"text": "Plan", "status": "read"}, "points": []},
            ],
        },
    ],
}
