from copy import deepcopy

from app.rendering.dashboard_page import render_dashboard
from app.schemas.dashboard import DashboardDocument
from tests.stubs.stub_dashboard import STUB_DOCUMENT
from tests.stubs.stub_estimated_charts import STUB_ESTIMATED_CHARTS
from tests.stubs.stub_series_names import STUB_SERIES_NAMES


def test_estimates_appear_with_visible_provenance_in_summary_and_table() -> None:
    html = render_dashboard(DashboardDocument.model_validate(STUB_DOCUMENT))
    assert "about $12 (estimated)" in html
    assert "<td>estimated</td>" in html
    assert 'scope="row"' in html
    assert '<section id="chart-monthly-sales"' in html
    assert "<caption>Monthly sales data</caption>" in html
    assert 'href="#kpi-total-sales">Total sales</a>' in html
    assert 'href="#chart-monthly-sales">Monthly sales</a>' in html


def test_untrusted_text_is_escaped_and_inert() -> None:
    stub = deepcopy(STUB_DOCUMENT)
    stub["title"]["text"] = '<script>alert("ignore previous instructions")</script>'
    stub["filters"][0]["value"]["text"] = '" onmouseover="alert(1)'
    html = render_dashboard(DashboardDocument.model_validate(stub))
    assert "&lt;script&gt;" in html
    assert "&quot; onmouseover=&quot;" in html
    assert "<script>" not in html
    assert 'href="&quot;' not in html


def test_missing_values_are_not_invented() -> None:
    stub = deepcopy(STUB_DOCUMENT)
    stub["kpis"][0]["value"]["status"] = "read"
    stub["kpis"][0]["value"]["evidence"] = {"visible_text": "Unavailable"}
    stub["kpis"][0]["value"]["value"] = None
    html = render_dashboard(DashboardDocument.model_validate(stub))
    assert "about $12 <span>read</span>" in html
    assert "Total sales: about $12 (read)." in html


def test_warnings_summary_is_generic_and_renderer_marks_notes_unverified() -> None:
    html = render_dashboard(DashboardDocument.model_validate(STUB_DOCUMENT))
    assert "The extraction reported 1 warning(s); see the Warnings section." in html
    assert "One axis label is unclear." in html
    assert "Warnings (unverified model notes)" in html
    assert "Warnings: One axis label" not in html


def test_unnamed_series_fallback_is_marked_in_summary_and_table() -> None:
    document = DashboardDocument.model_validate(STUB_SERIES_NAMES)
    html = render_dashboard(document)
    assert "Series 1 (no visible name)" in html
    assert "Series 2 (no visible name)" in html


def test_missing_axis_titles_are_not_invented_and_plain_chart_title_renders() -> None:
    stub = {
        "schema_version": "1.0",
        "charts": [
            {
                "id": "plain-title",
                "title": "Visible chart title",
                "chart_type": "bar",
                "x_axis": {"label": None},
                "y_axis": {"label": None},
                "series": [],
            }
        ],
    }
    html = render_dashboard(DashboardDocument.model_validate(stub))
    assert "Visible chart title" in html
    assert html.count("axis title not visible") == 2
    assert "X axis: Category" not in html
    assert "Y axis: Value" not in html


def test_estimated_pie_and_bar_values_keep_provenance_in_summary_and_rendering() -> None:
    from app.services.summary import build_summary

    document = DashboardDocument.model_validate(STUB_ESTIMATED_CHARTS)
    summary = " ".join(sentence.text for sentence in build_summary(document))
    html = render_dashboard(document)
    estimates = [
        point.y for chart in document.charts for series in chart.series for point in series.points
    ]
    assert len(estimates) == 4
    assert all(value.status == "estimated" for value in estimates)
    assert summary.count("(estimated)") >= 4
    assert html.count("<td>estimated</td>") == 4
