# Understand: Dashboard Reader

**Project:** GeeksforGeeks x OpenAI “Build with Codex” challenge  
**Build window:** six days, due 24 December 2026  
**Status:** research notes for the proposed MVP; no implementation has started.

## Target user

A blind or low-vision analyst who is handed a static screenshot of a BI dashboard created by someone else. They may not have access to the original report, its data, its source file, or its author. They need to understand the dashboard's structure and explore its information with a keyboard and screen reader.

## Problem

A dashboard screenshot is a single visual surface. Its visual grouping, chart titles, axes, KPI tiles, filters, and data labels do not become structured page content just because the image is shown in a browser. A generic image alternative can identify the image but cannot reliably give the analyst the chart-by-chart structure or tabular access needed for analysis. The product should produce a navigable HTML interpretation from the screenshot and preserve which numeric values were visibly printed versus inferred from chart geometry.

The intended flow is: upload one PNG/JPG screenshot; extract a structured representation; validate it; render landmarks, headings, chart summaries, real data tables, and keyboard-accessible navigation. Each numeric observation must be labelled read when transcribed from visible text or estimated when inferred from geometry. An estimate must never be announced as an unqualified fact.

## Existing tools and the gap

| Tool or guidance | What it contributes | What it assumes / remaining gap for this project |
| --- | --- | --- |
| [Olli](https://umwelt-data.github.io/olli/using/) | Converts data visualizations and diagrams into a keyboard-navigable tree with a summary and progressively detailed descriptions. It covers axes, legends, categories, and data points. | Starts with a visualization or diagram representation that can be converted into a tree. It does not establish screenshot-to-structured-data extraction for a reader without the source. |
| [Azimuth](https://www.tableau.com/research/publications/azimuth-designing-accessible-dashboards-screen-reader-users) | Research prototype for screen-reader-oriented dashboards, informed by co-design with screen-reader users and follow-up evaluation. Its specification-driven implementation renders dashboard components into standard web content. | The published system is built from a dashboard specification and its component data. It does not solve recovering a dashboard specification from a screenshot alone. |
| [AutoVizuA11y](https://github.com/feedzai/AutoVizuA11y) | React library for chart descriptions, keyboard exploration, shortcuts, and access to chart data. Its inputs include a chart component and props containing information about that visualization. | It enhances a developer-controlled chart and expects chart data/metadata. It does not recover information from a static screenshot when the reader lacks author/source access. |
| [Power BI accessibility guidance](https://learn.microsoft.com/en-in/power-bi/create-reports/desktop-accessibility-creating-reports) | Power BI includes keyboard navigation, screen-reader compatibility, high contrast, focus mode, and a screen-reader-friendly data table. Authors can configure alt text and tab order. | These features are part of the original Power BI report and depend in part on author setup. They help when the consumer can use the Power BI report; they do not transform an orphaned screenshot from an unknown dashboard into structured content. |

The opportunity is therefore a **reader-side screenshot bridge**, rather than another chart-authoring library: take a screenshot as the only input, infer a limited dashboard structure, and expose that interpretation in familiar HTML. This is a scoped MVP distinction, not a claim that no other research or product can perform image-to-chart extraction. Research here is limited to the named tools and sources listed below.

## Accessibility implications

The following WCAG 2.2 success criteria are directly relevant to the generated page. The linked W3C “Understanding” documents explain the criteria; they are informative guidance, not a claim of conformance by this project.

| WCAG 2.2 criterion | Application to Dashboard Reader |
| --- | --- |
| [1.1.1 Non-text Content (A)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html) | The source screenshot conveys information. The rendered page must provide text equivalents that serve the same purpose, including useful chart descriptions and underlying values where they can be recovered. |
| [1.3.1 Info and Relationships (A)](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html) | Visual grouping and relationships should be represented in semantic HTML: page sections, headings, labelled filters/KPIs, and tables with appropriate headers. |
| [2.1.1 Keyboard (A)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html) | All upload, navigation, and result interactions need keyboard operation. Chart exploration should not depend on pointer hover. |
| [2.4.3 Focus Order (A)](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html) | Sequential focus should follow a useful dashboard reading order and preserve meaning. Avoid positive tabindex values and focus traps. |
| [2.4.6 Headings and Labels (AA)](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html) | The page and each result section need descriptive headings; controls need labels that explain their purpose. |
| [4.1.2 Name, Role, Value (A)](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html) | Use native HTML controls where possible and expose appropriate names, roles, states, and values for any scripted controls. |

These criteria guide implementation and later evaluation; a generated page or this plan alone does not establish WCAG conformance. A real screen-reader and keyboard review remains necessary.

## Product boundaries and non-goals

- MVP handles one static PNG or JPG screenshot at a time. No multi-tab reports, live dashboards, or dashboard-platform integrations.
- The user is a reader who lacks the source, not the dashboard author editing an existing report.
- The app builds an accessible interpretation; it does not restore source data or claim pixel-perfect reconstruction.
- Exact printed values and inferred values remain distinct. If a value cannot be read or estimated responsibly, show it as unavailable rather than inventing it.
- Only synthetic dashboards and synthetic expected data belong in this repository. Never add real company or customer dashboards.
- Runtime vision uses the OpenAI API with a configurable model/effort and OPENAI_API_KEY; tests and CI use recorded responses without network access or a key.
- The first release is not a general OCR product, dashboard authoring suite, data-cleaning tool, or guarantee that every visual can be interpreted correctly.

## Known uncertainties

- Screenshot extraction can misread text, confuse chart types, or infer plausible but incorrect values. Provenance labels and explicit uncertainty are core product behavior, not optional polish.
- No user study or task benchmark has been run for this project. Research prototypes provide design direction, not proof that this MVP will meet user needs.
- The cheapest suitable OpenAI model and reasoning effort are not selected here. Benchmark configurable candidates against synthetic dashboards before choosing defaults; log the selected configuration and usage without logging secrets or image contents.
- Product-specific file limits, retention behavior, deployment, and model evaluation thresholds still need implementation decisions and documentation.

## Sources reviewed

All links below were opened during this Understand task.

1. [Olli — Getting Started](https://umwelt-data.github.io/olli/using/) — Olli's accessible tree structure, detail levels, keyboard use, and screen-reader setup.
2. [Azimuth — Tableau Research publication page](https://www.tableau.com/research/publications/azimuth-designing-accessible-dashboards-screen-reader-users) — study context and prototype summary.
3. [Azimuth — ASSETS 2023 paper (PDF)](https://www.tableau.com/sites/default/files/2023-11/azimuth-assets23.pdf) — opened sections describing specification-driven JSON dashboards, HTML/CSS/JavaScript rendering, components, and supported chart families.
4. [AutoVizuA11y — project repository](https://github.com/feedzai/AutoVizuA11y) — opened README describing chart/props inputs and chart accessibility features.
5. [AutoVizuA11y — Computer Graphics Forum paper](https://onlinelibrary.wiley.com/doi/10.1111/cgf.15099) — research framing and tool design.
6. [Microsoft Learn — Design Power BI reports for accessibility](https://learn.microsoft.com/en-in/power-bi/create-reports/desktop-accessibility-creating-reports) — built-in consumer features and author-configured alt text/tab order.
7. [W3C — WCAG 2.2 Understanding SC 1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html).
8. [W3C — WCAG 2.2 Understanding SC 1.3.1](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html).
9. [W3C — WCAG 2.2 Understanding SC 2.1.1](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html).
10. [W3C — WCAG 2.2 Understanding SC 2.4.3](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html).
11. [W3C — WCAG 2.2 Understanding SC 2.4.6](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html).
12. [W3C — WCAG 2.2 Understanding SC 4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html).
