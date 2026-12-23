"""Strict provenance-aware schema for one extracted dashboard.

Label fields accept bare strings and normalize them to read text observations for
compatibility with inconsistent model output. Series names remain strict. This
compatibility assumes the text was visibly printed; an invented label can
therefore be shown as read text. Numeric observations keep their strict
provenance contract and do not receive this conversion.
"""

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, model_validator

ShortText = Annotated[str, Field(min_length=1, max_length=500)]
Identifier = Annotated[
    str,
    Field(min_length=1, max_length=100, pattern=r"^[a-z0-9][a-z0-9_-]*$"),
]
Confidence = Literal["high", "medium", "low"]


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, strict=True)


class BoundingBox(StrictModel):
    x: float = Field(ge=0, le=1)
    y: float = Field(ge=0, le=1)
    width: float = Field(gt=0, le=1)
    height: float = Field(gt=0, le=1)

    @model_validator(mode="after")
    def stays_in_image(self) -> BoundingBox:
        if self.x + self.width > 1 or self.y + self.height > 1:
            raise ValueError("bounding box must stay within normalized image bounds")
        return self


class TextObservation(StrictModel):
    text: ShortText
    status: Literal["read"]
    bbox: BoundingBox | None = None


def _label_observation(value: object) -> object:
    if isinstance(value, str | int | float) and not isinstance(value, bool):
        return {"text": str(value), "status": "read"}
    return value


LabelObservation = Annotated[TextObservation, BeforeValidator(_label_observation)]


class ReadEvidence(StrictModel):
    visible_text: ShortText
    bbox: BoundingBox | None = None


class EstimatedEvidence(StrictModel):
    method: ShortText
    bbox: BoundingBox | None = None


class ReadNumericObservation(StrictModel):
    status: Literal["read"]
    value: float | None = Field(default=None, allow_inf_nan=False)
    display: ShortText
    unit: Annotated[str, Field(max_length=80)] | None = None
    evidence: ReadEvidence
    confidence: Confidence


class EstimatedNumericObservation(StrictModel):
    status: Literal["estimated"]
    value: float = Field(allow_inf_nan=False)
    display: ShortText
    unit: Annotated[str, Field(max_length=80)] | None = None
    evidence: EstimatedEvidence
    confidence: Confidence

    @model_validator(mode="after")
    def display_signals_estimate(self) -> EstimatedNumericObservation:
        normalized = self.display.casefold().lstrip()
        estimate_prefixes = ("about ", "approximately ", "~", "≈", "roughly ", "around ")
        if not normalized.startswith(estimate_prefixes):
            raise ValueError("estimated display must clearly signal approximation")
        return self


NumericObservation = Annotated[
    ReadNumericObservation | EstimatedNumericObservation,
    Field(discriminator="status"),
]


class Filter(StrictModel):
    label: LabelObservation
    value: LabelObservation


class KPI(StrictModel):
    id: Identifier
    label: LabelObservation
    value: NumericObservation


class AxisTick(StrictModel):
    value: NumericObservation


class Axis(StrictModel):
    label: LabelObservation | None
    unit: Annotated[str, Field(max_length=80)] | None = None
    scale: Literal["linear", "log", "time", "other"] | None = None
    categories: list[LabelObservation | NumericObservation] = Field(
        default_factory=list, max_length=200
    )
    ticks: list[AxisTick] = Field(default_factory=list, max_length=100)


class ChartPoint(StrictModel):
    x: LabelObservation | NumericObservation
    y: NumericObservation


class Series(StrictModel):
    name: TextObservation | None = None
    points: list[ChartPoint] = Field(max_length=500)


class Chart(StrictModel):
    id: Identifier
    title: LabelObservation
    chart_type: Literal["bar", "line", "area", "scatter", "pie", "table", "other"]
    x_axis: Axis | None = None
    y_axis: Axis | None = None
    series: list[Series] = Field(max_length=100)


class DashboardDocument(StrictModel):
    schema_version: Literal["1.0"]
    title: LabelObservation | None = None
    filters: list[Filter] = Field(default_factory=list, max_length=100)
    kpis: list[KPI] = Field(default_factory=list, max_length=100)
    charts: list[Chart] = Field(default_factory=list, max_length=100)
    warnings: list[ShortText] = Field(default_factory=list, max_length=100)

    @model_validator(mode="after")
    def ids_are_unique_within_sections(self) -> DashboardDocument:
        for section, items in (("kpis", self.kpis), ("charts", self.charts)):
            ids = [item.id for item in items]
            if len(ids) != len(set(ids)):
                raise ValueError(f"{section} ids must be unique")
        return self
