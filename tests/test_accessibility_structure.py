from copy import deepcopy
from html.parser import HTMLParser
from itertools import pairwise

from app.config import Settings
from app.rendering.dashboard_page import render_dashboard
from app.rendering.error_page import render_error_page
from app.rendering.upload_page import render_upload_page
from app.schemas.dashboard import DashboardDocument
from tests.stubs.stub_dashboard import STUB_DOCUMENT


class StructureParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.links: list[str] = []
        self.labelledby: list[str] = []
        self.describedby: list[str] = []
        self.label_text: dict[str, str] = {}
        self.headings: list[int] = []
        self.mains = 0
        self.lang: str | None = None
        self.title = False
        self.tables: list[dict[str, object]] = []
        self.table: dict[str, object] | None = None
        self.in_title = False
        self.current_heading: str | None = None
        self.lists: list[int] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "html":
            self.lang = values.get("lang")
        if tag == "title":
            self.in_title = True
        if tag == "main":
            self.mains += 1
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings.append(int(tag[1]))
            self.current_heading = values.get("id")
            if self.current_heading:
                self.label_text[self.current_heading] = ""
        if values.get("id"):
            self.ids.append(values["id"])
        if values.get("aria-labelledby"):
            self.labelledby.extend(values["aria-labelledby"].split())
        if values.get("aria-describedby"):
            self.describedby.extend(values["aria-describedby"].split())
        if tag == "a" and values.get("href", "").startswith("#"):
            self.links.append(values["href"][1:])
        if tag == "table":
            self.table = {"caption": False, "scoped": 0}
            self.tables.append(self.table)
        if self.table is not None and tag == "caption":
            self.table["caption"] = True
        if self.table is not None and tag == "th" and values.get("scope") in {"row", "col"}:
            self.table["scoped"] = int(self.table["scoped"]) + 1
        if tag in {"ul", "ol"}:
            self.lists.append(0)
        if tag == "li" and self.lists:
            self.lists[-1] += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        if tag == "table":
            self.table = None
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.current_heading = None
        if tag in {"ul", "ol"} and self.lists:
            self.lists.pop()

    def handle_data(self, data: str) -> None:
        if self.in_title and data.strip():
            self.title = True
        if self.current_heading and data.strip():
            self.label_text[self.current_heading] += data.strip()


def test_accessible_document_structure() -> None:
    html = render_dashboard(DashboardDocument.model_validate(STUB_DOCUMENT))
    parser = StructureParser()
    parser.feed(html)
    assert parser.lang == "en"
    assert parser.title
    assert parser.mains == 1
    assert parser.headings.count(1) == 1
    assert all(b <= a + 1 for a, b in pairwise(parser.headings))
    assert len(parser.ids) == len(set(parser.ids))
    assert all(target in parser.ids for target in parser.links)
    assert all(target in parser.ids for target in parser.labelledby)
    assert all(parser.label_text.get(target, "").strip() for target in parser.labelledby)
    assert parser.tables
    assert all(table["caption"] and table["scoped"] for table in parser.tables)
    assert all(parser.lists)


def test_empty_dashboard_has_no_empty_lists_or_tables() -> None:
    empty = {
        "schema_version": "1.0",
        "title": {"text": "Empty dashboard", "status": "read"},
    }
    parser = StructureParser()
    parser.feed(render_dashboard(DashboardDocument.model_validate(empty)))
    assert parser.headings == [1]
    assert not parser.tables
    assert not parser.lists


def test_shared_kpi_and_chart_identifier_keeps_ids_unique() -> None:
    shared = deepcopy(STUB_DOCUMENT)
    shared["charts"][0]["id"] = "total-sales"
    parser = StructureParser()
    parser.feed(render_dashboard(DashboardDocument.model_validate(shared)))
    assert len(parser.ids) == len(set(parser.ids))


def test_upload_and_error_accessibility_references_resolve() -> None:
    for html in (render_upload_page(Settings()), render_error_page("corrupt")):
        parser = StructureParser()
        parser.feed(html)
        assert parser.headings.count(1) == 1
        assert len(parser.ids) == len(set(parser.ids))
        assert all(target in parser.ids for target in parser.labelledby)
        assert all(target in parser.ids for target in parser.describedby)
