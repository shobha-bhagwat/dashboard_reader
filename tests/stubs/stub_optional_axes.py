"""Hand-written fake matching an untitled dashboard with pie and partial axes."""

STUB_OPTIONAL_AXES = {
    "schema_version": "1.0",
    "title": None,
    "charts": [
        {
            "id": "pie-share",
            "title": {"text": "Market share", "status": "read"},
            "chart_type": "pie",
            "series": [],
        },
        {
            "id": "bar-revenue",
            "title": {"text": "Revenue", "status": "read"},
            "chart_type": "bar",
            "x_axis": {
                "label": {"text": "Quarter", "status": "read"},
                "categories": [],
                "ticks": [],
            },
            "series": [],
        },
    ],
}
