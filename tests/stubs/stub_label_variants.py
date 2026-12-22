"""Hand-made label inputs for chart-point schema tests."""

_BASE = {
    "schema_version": "1.0",
    "charts": [
        {
            "id": "annual",
            "title": {"text": "Annual data", "status": "read"},
            "chart_type": "line",
            "series": [
                {
                    "name": {"text": "Revenue", "status": "read"},
                    "points": [
                        {
                            "x": None,
                            "y": {
                                "status": "read",
                                "value": 10,
                                "display": "10",
                                "evidence": {"visible_text": "10"},
                                "confidence": "high",
                            },
                        }
                    ],
                }
            ],
        }
    ],
}

STUB_NUMERIC_LABEL = {
    **_BASE,
    "charts": [
        {
            **_BASE["charts"][0],
            "series": [
                {
                    **_BASE["charts"][0]["series"][0],
                    "points": [{**_BASE["charts"][0]["series"][0]["points"][0], "x": 2025}],
                }
            ],
        }
    ],
}
STUB_STRING_LABEL = {
    **_BASE,
    "charts": [
        {
            **_BASE["charts"][0],
            "series": [
                {
                    **_BASE["charts"][0]["series"][0],
                    "points": [{**_BASE["charts"][0]["series"][0]["points"][0], "x": "2025"}],
                }
            ],
        }
    ],
}
STUB_NULL_POINT_LABEL = _BASE
STUB_NULL_OPTIONAL_AXIS_LABEL = {
    "schema_version": "1.0",
    "charts": [
        {
            "id": "annual",
            "title": {"text": "Annual data", "status": "read"},
            "chart_type": "line",
            "x_axis": {"label": None},
            "series": [],
        }
    ],
}
