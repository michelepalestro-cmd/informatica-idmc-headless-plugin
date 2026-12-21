---
type: "IDMC Lesson"
title: "One row per file from a SharePoint library: Indirect File Path with absolute, URL-encoded wildcard patterns"
description: "Set the source's advanced property Indirect File Path to an agent-side text file with one pattern per line, each a full server-relative path with spaces written `%20` (`/sites/<site>/Shared%20Documents/<folder>/*/*.*`;…"
tags: ["connections", "recipe", "403", "404"]
x-idmc-id: "L-CONN-103"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One row per file from a SharePoint library: Indirect File Path with absolute, URL-encoded wildcard patterns

Set the source's advanced property Indirect File Path to an agent-side text file with one pattern per line, each a full server-relative path with spaces written `%20` (`/sites/<site>/Shared%20Documents/<folder>/*/*.*`; `*` and `?` work). Each matching file becomes one row and is downloaded. Relative or unencoded patterns produce broken URLs (404 or 403 in the session log). A `*` directly under the library also walks SharePoint's internal Forms folder and aborts the read with 'String index out of range: -1', so list the business folders by name. Use the flow run order when two flows of one mapping both download, so the downloads do not overlap.

# Evidence

three runs returned 0 rows while the pattern format was wrong; the final pattern file returned one row per file (27)[^evidence]

[^evidence]: Field evidence
