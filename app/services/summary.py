"""Build deterministic plain-language summaries from validated dashboards."""

from __future__ import annotations

from dataclasses import dataclass

from app.schemas.dashboard import (
    Axis,
    DashboardDocument,
    NumericObservation,
    TextObservation,
)


@dataclass(frozen=True)
class SummarySentence:
    text: str
    source_ids: tuple[str, ...]


def _text(observation: TextObservation | None) -> str | None:
    return observation.text if observation is not None else None


def _numeric(observation: NumericObservation | None) -> str | None:
    if observation is None:
        return None
    return f"{observation.display} ({observation.status})"


def _axis_description(axis: Axis | None) -> str | None:
    if axis is None:
        return None
    label = _text(axis.label)
    if label is None:
        return None
    return f"{label} (unit: {axis.unit})" if axis.unit else label


def build_summary(document: DashboardDocument) -> list[SummarySentence]:
    """Return deterministic sentences and the validated element IDs they describe."""
    sentences: list[SummarySentence] = []

    if document.title is None:
        sentences.append(SummarySentence("No title was visible.", ()))

    for kpi in document.kpis:
        value = _numeric(kpi.value)
        label = _text(kpi.label)
        if value is not None and label is not None:
            sentences.append(SummarySentence(f"{label}: {value}.", (f"kpi-{kpi.id}",)))

    if document.filters:
        filters = [(_text(item.label), _text(item.value)) for item in document.filters]
        if all(label is not None and value is not None for label, value in filters):
            details = "; ".join(f"{label}: {value}" for label, value in filters)
            sentences.append(SummarySentence(f"Filters: {details}.", ("filters",)))

    for chart in document.charts:
        title = _text(chart.title) or "Untitled chart"
        axes = [
            description
            for description in (
                _axis_description(chart.x_axis),
                _axis_description(chart.y_axis),
            )
            if description is not None
        ]
        axis_text = f" Axes: {', '.join(axes)}." if axes else ""
        sentences.append(
            SummarySentence(
                f"{title} is a {chart.chart_type} chart.{axis_text}",
                (f"chart-{chart.id}",),
            )
        )

        for series_index, series in enumerate(chart.series, start=1):
            name = (
                _text(series.name)
                if series.name is not None
                else f"Series {series_index} (no visible name)"
            )
            points = series.points
            if not points or any(point.y.value is None for point in points):
                continue
            highest = max(points, key=lambda point: point.y.value)
            lowest = min(points, key=lambda point: point.y.value)
            high_x = (
                _text(highest.x) if isinstance(highest.x, TextObservation) else _numeric(highest.x)
            )
            low_x = _text(lowest.x) if isinstance(lowest.x, TextObservation) else _numeric(lowest.x)
            high_y = _numeric(highest.y)
            low_y = _numeric(lowest.y)
            if None in (high_x, low_x, high_y, low_y):
                continue
            text = f"{name}: lowest {low_y} at {low_x}; highest {high_y} at {high_x}."
            if any(point.y.status == "estimated" for point in points):
                text += " Lowest and highest are based partly on estimated values."
            sentences.append(SummarySentence(text, (f"chart-{chart.id}",)))

    if document.warnings:
        sentences.append(
            SummarySentence(
                f"The extraction reported {len(document.warnings)} warning(s); "
                "see the Warnings section.",
                ("warnings",),
            )
        )
    return sentences
