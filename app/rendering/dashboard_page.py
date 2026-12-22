"""Safe, semantic HTML rendering for validated dashboard documents."""

from __future__ import annotations

from html import escape

from app.schemas.dashboard import Chart, DashboardDocument, NumericObservation, TextObservation
from app.services.summary import SummarySentence, build_summary


def _e(value: str) -> str:
    return escape(value, quote=True)


def _numeric(value: NumericObservation) -> str:
    return _e(value.display)


def _provenance(value: NumericObservation) -> str:
    return _e(value.status)


def _observation(value: TextObservation | NumericObservation) -> str:
    if isinstance(value, TextObservation):
        return _e(value.text)
    return f"{_numeric(value)} <span>{_provenance(value)}</span>"


def _summary_item(item: SummarySentence, labels: dict[str, str]) -> str:
    links = " ".join(
        f'<a href="#{_e(source)}">{_e(labels.get(source, source))}</a>'
        for source in item.source_ids
    )
    suffix = f" <span>Source: {links}</span>" if links else ""
    return f"<li>{_e(item.text)}{suffix}</li>"


def _section_heading(title: str, level: int = 2, identifier: str | None = None) -> str:
    id_attr = f' id="{_e(identifier)}"' if identifier is not None else ""
    return f"<h{level}{id_attr}>{_e(title)}</h{level}>"


def _kpi_table(document: DashboardDocument) -> str:
    rows = []
    for kpi in document.kpis:
        value = _observation(kpi.value)
        rows.append(
            f'<tr id="kpi-{_e(kpi.id)}"><th scope="row">{_e(kpi.label.text)}</th>'
            f"<td>{value}</td><td>{_provenance(kpi.value)}</td></tr>"
        )
    return (
        "<table><caption>Key performance indicators</caption><thead><tr>"
        '<th scope="col">Measure</th><th scope="col">Value</th>'
        '<th scope="col">Provenance</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>"
    )


def _chart(chart: Chart) -> str:
    rows = []
    series_headers = []
    for series_index, series in enumerate(chart.series, start=1):
        series_name = (
            series.name.text
            if series.name is not None
            else f"Series {series_index} (no visible name)"
        )
        series_headers.append(series_name)
        for point in series.points:
            rows.append(
                f'<tr><th scope="row">{_e(series_name)}: '
                f"{_observation(point.x)}</th><td>{_numeric(point.y)}</td>"
                f"<td>{_provenance(point.y)}</td></tr>"
            )
    x_label = (
        chart.x_axis.label.text if chart.x_axis and chart.x_axis.label else "axis title not visible"
    )
    y_label = (
        chart.y_axis.label.text if chart.y_axis and chart.y_axis.label else "axis title not visible"
    )
    x_unit = f" ({chart.x_axis.unit})" if chart.x_axis and chart.x_axis.unit else ""
    y_unit = f" ({chart.y_axis.unit})" if chart.y_axis and chart.y_axis.unit else ""
    table = (
        f"<table><caption>{_e(chart.title.text)} data</caption>"
        '<thead><tr><th scope="col">Series: '
        f"{_e(', '.join(series_headers))}; "
        f'{_e(x_label + x_unit)}</th><th scope="col">{_e(y_label + y_unit)}</th>'
        '<th scope="col">Provenance</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>"
        if rows
        else ""
    )
    axis_text = " ".join(
        part
        for part in (
            f"X axis: {_e(x_label + x_unit)}." if chart.x_axis is not None else "",
            f"Y axis: {_e(y_label + y_unit)}." if chart.y_axis is not None else "",
        )
        if part
    )
    return (
        f'<section id="chart-{_e(chart.id)}" '
        f'aria-labelledby="chart-heading:{_e(chart.id)}"><h3 '
        f'id="chart-heading:{_e(chart.id)}">{_e(chart.title.text)}</h3>'
        f"<p>{_e(chart.chart_type)} chart. {axis_text}</p>"
        f"{table}</section>"
    )


def render_dashboard(document: DashboardDocument, css_href: str = "/static/app.css") -> str:
    """Render complete HTML with escaped data and semantic tables and landmarks."""
    sentences = build_summary(document)
    title = document.title.text if document.title is not None else "Untitled dashboard"
    labels = {f"kpi-{item.id}": item.label.text for item in document.kpis}
    labels.update({f"chart-{item.id}": item.title.text for item in document.charts})
    labels["filters"] = "Filters"
    labels["warnings"] = "Warnings"
    summary = "".join(_summary_item(item, labels) for item in sentences)
    summary_section = (
        f'<section aria-labelledby="summary-heading">'
        f"{_section_heading('Summary', identifier='summary-heading')}<ul>{summary}</ul>"
        "</section>"
        if sentences
        else ""
    )
    filters = "".join(
        f"<li>{_e(item.label.text)}: {_e(item.value.text)}</li>" for item in document.filters
    )
    filter_section = (
        f'<section id="filters" aria-labelledby="filters-heading">'
        f"{_section_heading('Filters', identifier='filters-heading')}<ul>{filters}</ul></section>"
        if document.filters
        else ""
    )
    warnings = (
        f'<section id="warnings" aria-labelledby="warnings-heading">'
        f"{_section_heading('Warnings (unverified model notes)', identifier='warnings-heading')}"
        f"<ul>{''.join(f'<li>{_e(item)}</li>' for item in document.warnings)}</ul></section>"
        if document.warnings
        else ""
    )
    charts = "".join(_chart(chart) for chart in document.charts)
    kpis = (
        f'<section aria-labelledby="kpis-heading">'
        f"{_section_heading('Key performance indicators', identifier='kpis-heading')}"
        f"{_kpi_table(document)}</section>"
        if document.kpis
        else ""
    )
    chart_section = (
        f'<section aria-labelledby="charts-heading">'
        f"{_section_heading('Charts', identifier='charts-heading')}{charts}</section>"
        if document.charts
        else ""
    )
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{_e(title)}</title><link rel="stylesheet" '
        f'href="{_e(css_href)}"></head><body><a class="skip-link" href="#main">'
        "Skip to main content</a><header>"
        f'<h1>{_e(title)}</h1></header><main id="main">'
        f"{summary_section}{filter_section}{kpis}{chart_section}{warnings}"
        "</main></body></html>"
    )
