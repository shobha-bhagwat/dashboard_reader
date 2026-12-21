import pytest
from pydantic import ValidationError

from app.schemas.dashboard import DashboardDocument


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
