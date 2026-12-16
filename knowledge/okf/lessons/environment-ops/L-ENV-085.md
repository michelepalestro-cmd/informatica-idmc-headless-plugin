---
type: "IDMC Lesson"
title: "Tableau tile SQL and workbook-XML traps: '<' reads as a parameter (400011), SQL newline entities, sort order, backgrounder budget, browser-save rewrites"
description: "(1) Custom SQL: any `<` followed later by a `>` is parsed as a parameter reference, and the REST publish fails after about 3 min with 400011 'non-existent parameter': write comparisons the other way round (`500 > status…"
tags: ["environment-ops", "gotcha", "500"]
x-idmc-id: "L-ENV-085"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau tile SQL and workbook-XML traps: '<' reads as a parameter (400011), SQL newline entities, sort order, backgrounder budget, browser-save rewrites

(1) Custom SQL: any `<` followed later by a `>` is parsed as a parameter reference, and the REST publish fails after about 3 min with 400011 'non-existent parameter': write comparisons the other way round (`500 > status`, `x >= a AND b >= x`, BETWEEN), keep comments and `[...]` offsets out of tile SQL, and lint every tile query for `<` before publishing; never paste a collector's or a mapping's SQL into a tile unchanged. (2) Tableau stores SQL newlines as `&#10;`/`&#13;`: a patch that compares or replaces SQL without mapping them rewrites the SQL on every run, and a drift keeper then republishes in a loop. (3) Order: sorting a warehouse view does nothing for a sheet; carry an explicit row-number column in the custom SQL and sort the sheet by MIN(<that column>), and check that the SQL does not also filter out the rows you expect (a 'newest first' list missed new rows that a status filter excluded); `getSummaryDataAsync` returns rows in sheet order with column captions as names. (4) Budget: Tableau Cloud gives 8 backgrounder hours a day per Creator licence; a refresh every 5 min would need about 15 h, so cap data-triggered refreshes (about 180 min a day). See also [L-ENV-061](../environment-ops/L-ENV-061.md) (a dashboard sheet added by XML needs a window and a viewpoint) and [L-ENV-063](../environment-ops/L-ENV-063.md). (5) A save of the workbook in the browser's web editor rewrote the whole file in a newer workbook object model: every relation then appeared twice and every hash changed, so diff normalised SQL, zones and text instead of raw XML, and make scripted editors accept both shapes.

# Evidence

Publishes failed with 400011 until the comparisons were rewritten, then published and rendered (2026-09-28); the newline drift loop, the sort and filter misses and the backgrounder arithmetic observed on publishes and extract jobs (2026-09-28 to 2026-10-02); a browser save rewrote a workbook in the newer object model (2026-09-30)[^evidence]

[^evidence]: Field evidence
