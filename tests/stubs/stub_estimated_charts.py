"""Hand-made estimate coverage for pie and bar chart rendering tests."""

STUB_ESTIMATED_CHARTS = {
    "schema_version": "1.0",
    "title": {"text": "Synthetic estimates", "status": "read"},
    "charts": [
        {
            "id": "share",
            "title": {"text": "Synthetic pie", "status": "read"},
            "chart_type": "pie",
            "series": [
                {
                    "name": {"text": "Share", "status": "read"},
                    "points": [
                        {
                            "x": {"text": "A", "status": "read"},
                            "y": {
                                "status": "estimated",
                                "value": 60,
                                "display": "about 60%",
                                "unit": "%",
                                "evidence": {"method": "estimated pie share"},
                                "confidence": "low",
                            },
                        },
                        {
                            "x": {"text": "B", "status": "read"},
                            "y": {
                                "status": "estimated",
                                "value": 40,
                                "display": "about 40%",
                                "unit": "%",
                                "evidence": {"method": "estimated pie share"},
                                "confidence": "low",
                            },
                        },
                    ],
                }
            ],
        },
        {
            "id": "units",
            "title": {"text": "Synthetic bars", "status": "read"},
            "chart_type": "bar",
            "x_axis": {"label": None, "ticks": []},
            "y_axis": {
                "label": None,
                "ticks": [
                    {
                        "value": {
                            "status": "read",
                            "value": 0,
                            "display": "0",
                            "evidence": {"visible_text": "0"},
                            "confidence": "high",
                        }
                    },
                    {
                        "value": {
                            "status": "read",
                            "value": 100,
                            "display": "100",
                            "evidence": {"visible_text": "100"},
                            "confidence": "high",
                        }
                    },
                ],
            },
            "series": [
                {
                    "name": {"text": "Units", "status": "read"},
                    "points": [
                        {
                            "x": {"text": "A", "status": "read"},
                            "y": {
                                "status": "estimated",
                                "value": 25,
                                "display": "about 25",
                                "evidence": {
                                    "method": "estimated from bar height and y-axis ticks"
                                },
                                "confidence": "low",
                            },
                        },
                        {
                            "x": {"text": "B", "status": "read"},
                            "y": {
                                "status": "estimated",
                                "value": 75,
                                "display": "about 75",
                                "evidence": {
                                    "method": "estimated from bar height and y-axis ticks"
                                },
                                "confidence": "low",
                            },
                        },
                    ],
                }
            ],
        },
    ],
}
