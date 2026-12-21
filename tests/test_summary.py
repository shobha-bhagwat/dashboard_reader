from copy import deepcopy

from app.schemas.dashboard import DashboardDocument
from app.services.summary import build_summary
from tests.stubs.stub_dashboard import STUB_DOCUMENT


def test_summary_covers_dashboard_and_preserves_estimate_provenance() -> None:
    summary = build_summary(DashboardDocument.model_validate(STUB_DOCUMENT))
    texts = [item.text for item in summary]
    assert any("Total sales: about $12 (estimated)" in text for text in texts)
    assert any("Filters: Region: West" in text for text in texts)
    assert any("Monthly sales is a bar chart" in text for text in texts)
    assert any("about $12 (estimated)" in text for text in texts)
    assert texts[-1] == "The extraction reported 1 warning(s); see the Warnings section."
    assert summary[0].source_ids == ("kpi-total-sales",)


def test_missing_chart_value_skips_extreme_sentence() -> None:
    stub = deepcopy(STUB_DOCUMENT)
    stub["charts"][0]["series"][0]["points"][0]["y"]["value"] = None
    document = DashboardDocument.model_validate(stub)
    assert not any("lowest" in item.text for item in build_summary(document))


def test_read_kpi_with_missing_numeric_value_keeps_display() -> None:
    stub = deepcopy(STUB_DOCUMENT)
    stub["kpis"][0]["value"]["status"] = "read"
    stub["kpis"][0]["value"]["value"] = None
    stub["kpis"][0]["value"]["evidence"] = {"visible_text": "about $12"}
    summary = build_summary(DashboardDocument.model_validate(stub))
    assert summary[0].text == "Total sales: about $12 (read)."


def test_extremes_use_explicit_wording_and_estimate_notice() -> None:
    summary = build_summary(DashboardDocument.model_validate(STUB_DOCUMENT))
    assert any(
        "Revenue: lowest $8 (read) at Jan; highest about $12 (estimated) at Feb."
        " Lowest and highest are based partly on estimated values." in item.text
        for item in summary
    )
