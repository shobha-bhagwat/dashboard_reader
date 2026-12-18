# Dashboard Reader 

Dashboard Reader turns a screenshot of a business-intelligence dashboard into an accessible page that blind and low-vision users can navigate with a keyboard and a screen reader.

# The Problem:

Analysts are often handed dashboards they did not build. Charts, KPI tiles and filters are frequently just images, so screen readers skip them or announce "image". Existing accessibility tools generally work only when the creator controls the dashboard's source. This project targets the reader who has nothing but the finished dashboard.

# How it works:

Upload a PNG or JPG screenshot of a dashboard.
A vision model extracts the structure into validated JSON: title, filters, headline KPIs, and each chart's type, axes and series.
A renderer builds a new page with landmarks, headings, real data tables, a plain-language summary and keyboard navigation.

# Honesty about numbers:

Every value is labelled either "read", meaning it was printed on the image, or "estimated", meaning it was inferred from chart geometry. Estimates are never presented as facts.

# Built with Codex:

This project is built solo for the GeeksforGeeks × OpenAI Build with Codex challenge, using ChatGPT and Codex across all eight lifecycle stages: Understand, Plan, Build, Test, Review, Document, Ship and Automate. The commit history, AGENTS.md and EVIDENCE.md record the prompts, models and reasoning effort used at each stage.

# Planned quality checks:

Accuracy will be measured on synthetic dashboards generated from known data. Uploaded images are treated as untrusted input, so any text inside them cannot act as instructions. The repository contains no real company data.

# Planned tech stack:

Python 3.12 and FastAPI, a plain HTML, CSS and JavaScript front end, pytest and ruff for checks, GitHub Actions for continuous integration, and the OpenAI API for vision extraction.

# Status:

In active development, with a working release due on 24 December 2026. Multi-tab dashboards are out of scope for this first version.
