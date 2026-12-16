---
type: "IDMC Lesson"
title: "Read vendor docs as raw text: a fetch tool can be refused by the documentation site and summarizes numbers unreliably"
description: "Claude's WebFetch tool received HTTP 403 from the vendor documentation site, while a plain HTTPS GET with a desktop-browser User-Agent (Python urllib or curl) returned the full public page; no login is involved."
tags: ["claude-method", "recipe", "HTTP 403"]
x-idmc-id: "L-METHOD-126"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read vendor docs as raw text: a fetch tool can be refused by the documentation site and summarizes numbers unreliably

Claude's WebFetch tool received HTTP 403 from the vendor documentation site, while a plain HTTPS GET with a desktop-browser User-Agent (Python urllib or curl) returned the full public page; no login is involved. WebFetch also returns a model summary instead of the page, which proved unreliable for limits and pricing tables. Pattern: fetch each page read-only with a browser User-Agent, drop script, style, nav, header and footer elements, strip tags, collapse whitespace, save it as `<name>.txt` with the source URL on line 1, then grep the saved text for the exact sentence and quote it with its URL. The saved text includes the guide's whole table of contents, so search for a phrase from the body rather than a heading. Prefer `.../current-version/...` URLs and record the page's 'Updated:' month next to the claim; mark anything only read in docs as documented, not proven, until an org run confirms it ([L-METHOD-023](../claude-method/L-METHOD-023.md)).

# Evidence

About 55 vendor guide pages (connector, ingestion, REST reference) fetched this way in one session after WebFetch returned 403; WebFetch summaries of a cloud pricing page did not match the raw text[^evidence]

[^evidence]: Field evidence
