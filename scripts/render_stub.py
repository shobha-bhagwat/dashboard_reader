"""Render the hand-written test stub to a local, disk-openable HTML file."""

import sys
from importlib import import_module
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))

render_dashboard = import_module("app.rendering.dashboard_page").render_dashboard
DashboardDocument = import_module("app.schemas.dashboard").DashboardDocument
STUB_DOCUMENT = import_module("tests.stubs.stub_dashboard").STUB_DOCUMENT


def main() -> None:
    output = root / "out"
    output.mkdir(exist_ok=True)
    document = DashboardDocument.model_validate(STUB_DOCUMENT)
    (output / "stub_dashboard.html").write_text(
        render_dashboard(document, css_href="app.css"), encoding="utf-8"
    )
    (output / "app.css").write_text(
        (root / "app" / "static" / "app.css").read_text(encoding="utf-8"),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
