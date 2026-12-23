import pytest
from pydantic import ValidationError

from app.schemas.dashboard import DashboardDocument
from tests.stubs.stub_label_variants import (
    STUB_NULL_OPTIONAL_AXIS_LABEL,
    STUB_NULL_POINT_LABEL,
    STUB_NUMERIC_LABEL,
    STUB_STRING_LABEL,
)


def document(value: dict) -> dict:
    kpi = {
        "id": "revenue",
        "label": {"text": "Revenue", "status": "read"},
        "value": value,
    }
    return {
        "schema_version": "1.0",
        "title": {"text": "Quarterly revenue", "status": "read"},
        "filters": [],
        "kpis": [kpi],
        "charts": [],
    }


def read_value(**overrides: object) -> dict:
    result = {
        "status": "read",
        "value": 125000,
        "display": "$125,000",
        "unit": "USD",
        "evidence": {"visible_text": "$125,000"},
        "confidence": "high",
    }
    result.update(overrides)
    return result


def test_valid_read_number_and_dashboard_are_accepted() -> None:
    parsed = DashboardDocument.model_validate(document(read_value()))
    assert parsed.kpis[0].value.status == "read"


def test_plain_string_label_fields_are_normalized_to_read_text() -> None:
    raw = document(read_value())
    raw["title"] = "Revenue dashboard"
    raw["kpis"][0]["label"] = "Revenue"
    raw["charts"] = [
        {
            "id": "sales",
            "title": "Sales",
            "chart_type": "bar",
            "series": [],
            "x_axis": {"label": "Quarter", "categories": ["Q1"], "ticks": []},
            "y_axis": {"label": None, "ticks": []},
        }
    ]
    parsed = DashboardDocument.model_validate(raw)
    assert parsed.title.text == "Revenue dashboard"
    assert parsed.charts[0].title.text == "Sales"
    assert parsed.charts[0].x_axis.categories[0].text == "Q1"


def test_plain_string_numeric_and_series_name_are_rejected() -> None:
    raw = document(read_value())
    raw["kpis"][0]["value"] = "125"
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(raw)


def test_bare_numeric_chart_point_label_becomes_read_text() -> None:
    point = DashboardDocument.model_validate(STUB_NUMERIC_LABEL).charts[0].series[0].points[0]
    assert point.x.text == "2025"
    assert point.x.status == "read"


def test_bare_string_chart_point_label_remains_read_text() -> None:
    point = DashboardDocument.model_validate(STUB_STRING_LABEL).charts[0].series[0].points[0]
    assert point.x.text == "2025"
    assert point.x.status == "read"


def test_null_chart_point_label_is_rejected_but_optional_axis_label_is_allowed() -> None:
    with pytest.raises(ValidationError, match="valid dictionary or instance of TextObservation"):
        DashboardDocument.model_validate(STUB_NULL_POINT_LABEL)
    parsed = DashboardDocument.model_validate(STUB_NULL_OPTIONAL_AXIS_LABEL)
    assert parsed.charts[0].x_axis.label is None
    raw = document(read_value())
    raw["charts"] = [
        {
            "id": "sales",
            "title": "Sales",
            "chart_type": "bar",
            "series": [{"name": "Revenue", "points": []}],
        }
    ]
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(raw)


def test_untagged_number_is_rejected() -> None:
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(document({"value": 12}))


def test_extra_keys_are_rejected() -> None:
    invalid = document(read_value())
    invalid["surprise"] = "no"
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(invalid)


def test_estimated_value_without_method_is_rejected() -> None:
    estimate = {"status": "estimated", "value": 10, "display": "about 10", "confidence": "low"}
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(document(estimate))


def test_read_value_without_visible_text_is_rejected() -> None:
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(document(read_value(evidence={"method": "OCR"})))


def test_out_of_range_bbox_is_rejected() -> None:
    bbox = {"x": 0.8, "y": 0, "width": 0.3, "height": 0.2}
    value = read_value(evidence={"visible_text": "125000", "bbox": bbox})
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(document(value))


def test_estimated_value_requires_approximate_display() -> None:
    estimate = {
        "status": "estimated",
        "value": 10,
        "display": "10",
        "confidence": "low",
        "evidence": {"method": "bar height"},
    }
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(document(estimate))


@pytest.mark.parametrize("prefix", ["about", "approximately", "~", "≈", "roughly", "around"])
def test_estimated_display_accepts_approximation_prefixes(prefix: str) -> None:
    estimate = {
        "status": "estimated",
        "value": 10,
        "display": f"{prefix} 10",
        "confidence": "low",
        "evidence": {"method": "bar height"},
    }
    assert DashboardDocument.model_validate(document(estimate)).kpis[0].value.status == "estimated"


def test_warnings_are_bounded() -> None:
    invalid = document(read_value())
    invalid["warnings"] = ["warning"] * 101
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(invalid)


def test_warnings_accept_bounded_text() -> None:
    valid = document(read_value())
    valid["warnings"] = ["Chart labels are partially obscured."]
    assert DashboardDocument.model_validate(valid).warnings == [
        "Chart labels are partially obscured."
    ]


def test_duplicate_kpi_ids_are_rejected() -> None:
    invalid = document(read_value())
    invalid["kpis"].append(invalid["kpis"][0])
    with pytest.raises(ValidationError, match="kpis ids must be unique"):
        DashboardDocument.model_validate(invalid)


def test_duplicate_chart_ids_are_rejected() -> None:
    chart = {
        "id": "chart-1",
        "title": {"text": "Sales", "status": "read"},
        "chart_type": "bar",
        "x_axis": None,
        "y_axis": None,
        "series": [],
    }
    invalid = document(read_value())
    invalid["charts"] = [chart, chart]
    with pytest.raises(ValidationError, match="charts ids must be unique"):
        DashboardDocument.model_validate(invalid)


@pytest.mark.parametrize("identifier", ["A", "has space", "x/y", "", "_start"])
def test_unsafe_identifiers_are_rejected(identifier: str) -> None:
    invalid = document(read_value())
    invalid["kpis"][0]["id"] = identifier
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(invalid)


def test_identifier_accepts_safe_characters_and_maximum_length() -> None:
    valid = document(read_value())
    valid["kpis"][0]["id"] = "a" + "b" * 99
    assert DashboardDocument.model_validate(valid).kpis[0].id == "a" + "b" * 99


def test_identifier_rejects_more_than_one_hundred_characters() -> None:
    invalid = document(read_value())
    invalid["kpis"][0]["id"] = "a" * 101
    with pytest.raises(ValidationError):
        DashboardDocument.model_validate(invalid)
