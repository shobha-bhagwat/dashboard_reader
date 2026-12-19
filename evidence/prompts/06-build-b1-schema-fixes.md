# Prompt 06: Build B1 Schema Fixes

- Date sent: 20 Dec 2026
- Model / effort: 6 Luna / Medium

## Message 1 (small edit)

~~~text
FOR THIS TASK: I am using model 6 Luna at Medium effort , because these are small, well-specified schema and lint fixes. Record this exactly in EVIDENCE.md under the B1 entry.
Real check output from my machine "PS C:\Users\shobh\Documents\dashboard_reader> .\.venv\Scripts\ruff.exe check .
app\schemas\dashboard.py:97:101: E501 Line too long (104 > 100)
   |
95 |     unit: Annotated[str, Field(max_length=80)] | None = None
96 |     scale: Literal["linear", "log", "time", "other"] = "linear"
97 |     categories: list[TextObservation | NumericObservation] = Field(default_factory=list, max_length=200)
   |                                                                                                     ^^^^ E501
98 |     ticks: list[AxisTick] = Field(default_factory=list, max_length=100)
   |

app\services\image_validation.py:39:101: E501 Line too long (118 > 100)
   |
37 |     if content_type and content_type.lower().split(";", 1)[0].strip() != expected_mime:
38 |         raise ImageValidationError("Declared MIME type does not match the file extension.")
39 |     magic_ok = data.startswith(b"\x89PNG\r\n\x1a\n") if expected_format == "PNG" else data.startswith(b"\xff\xd8\xff")
   |                                                                                                     ^^^^^^^^^^^^^^^^^^ E501
40 |     if not magic_ok:
41 |         raise ImageValidationError("Image signature does not match the file extension.")
   |

app\services\image_validation.py:46:101: E501 Line too long (101 > 100)
   |
44 |         with Image.open(io.BytesIO(data)) as source:
45 |             if source.format != expected_format:
46 |                 raise ImageValidationError("Decoded image format does not match the file extension.")
   |                                                                                                     ^ E501
47 |             width, height = source.size
48 |             if width <= 0 or height <= 0 or width * height > max_pixels:
   |

tests\test_image_validation.py:48:101: E501 Line too long (101 > 100)
   |
46 | def test_pixel_limit_is_checked_from_header() -> None:
47 |     with pytest.raises(ImageValidationError, match="pixel limit"):
48 |         validate_image(image_bytes("PNG", (100, 100)), "dashboard.png", "image/png", max_pixels=9999)
   |                                                                                                     ^ E501
   |

tests\test_schema.py:59:101: E501 Line too long (116 > 100)
   |
58 | def test_out_of_range_bbox_is_rejected() -> None:
59 |     value = read_value(evidence={"visible_text": "125000", "bbox": {"x": 0.8, "y": 0, "width": 0.3, "height": 0.2}})
   |                                                                                                     ^^^^^^^^^^^^^^^^ E501
60 |     with pytest.raises(ValidationError):
61 |         DashboardDocument.model_validate(document(value))
   |

tests\test_schema.py:65:101: E501 Line too long (127 > 100)
   |
64 | def test_estimated_value_requires_approximate_display() -> None:
65 |     estimate = {"status": "estimated", "value": 10, "display": "10", "confidence": "low", "evidence": {"method": "bar height"}}
   |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^ E501
66 |     with pytest.raises(ValidationError):
67 |         DashboardDocument.model_validate(document(estimate))
   |

Found 6 errors.".
Fix: (1) add a bounded warnings list to DashboardDocument and tests for it;
(2) fix the lint and format failures without suppressing rules; (3) accept
"≈", "roughly" and "around" as estimate prefixes, with tests; (4) reject
duplicate ids within kpis and within charts, with tests. Do not change
anything else. Run the AGENTS.md checks using the existing .venv and show
real output.
~~~

## Message 2 (small edit)

~~~text
FOR THIS TASK: I am using model 6 Luna at effort Medium, because this is a small mechanical documentation edit. Record this.
Do not write code and do not change any existing recorded model or effort.
In EVIDENCE.md, stage 3: (a) keep the original B1 entry's values; add a
correction note that the picker label is "<exact picker label>" where
earlier entries said "GPT-6 Luna"; (b) add a separate "B1 follow-up:
schema and lint fixes" entry with its own model, effort and reason;
(c) note that the Codex sandbox has no network, so install and build
ran on the user's machine, and pytest and ruff were also run by Codex in
the user-created .venv; (d) record the decision to represent bounding boxes
as normalized x, y, width, height; (e) link both prompt files. Paste this
real output verbatim under check output: attached. Do not
claim any other checks. Leave the PR link pending.
~~~
