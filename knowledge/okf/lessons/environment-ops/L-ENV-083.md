---
type: "IDMC Lesson"
title: "An open embedded BI view stays bound to the workbook revision it loaded: republished data needs a fresh session (hidden-twin swap), not a data refresh"
description: "When fresh IDMC output reaches the BI tool by republishing the workbook (every extract push or publish creates a new revision, L-ENV-081), `refreshDataAsync()` on an already-open embedded `<tableau-viz>`, the toolbar Re…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-083"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An open embedded BI view stays bound to the workbook revision it loaded: republished data needs a fresh session (hidden-twin swap), not a data refresh

When fresh IDMC output reaches the BI tool by republishing the workbook (every extract push or publish creates a new revision, [L-ENV-081](../environment-ops/L-ENV-081.md)), `refreshDataAsync()` on an already-open embedded `<tableau-viz>`, the toolbar Refresh and a page's own poll all keep showing the old revision, so near-real-time data 'does not show up' until a full page reload while every pipeline hop is green. Before debugging IDMC for a 'missing' record, check whether the open view is bound to an old revision. Fix: publish a tiny 'last finished push' JSON next to the page (written by the push service) and poll it about every 10 s with a 5 s fetch timeout (a hung fetch otherwise leaves the checker busy for good). When a newer push lands, open a new session: resetting the visible viz's `src` (with a cache-buster such as `?:refresh=y&_t=<now>`) blanks the page for about 5 s and jumps to the top, so load the new session into a second viz stacked under the visible one (z-index and `pointer-events: none`, not `visibility: hidden`, because browsers throttle hidden cross-origin iframes) and swap it in on `firstinteractive` (about 3-11 s per swap; viz at full height so the outer page keeps its scroll; exactly one viz left afterwards). Take the 'last seen push' baseline when the session opens, not at the first poll, or a push that lands in that gap is never shown. Hold automatic swaps for about 1 minute after the user clicks a mark, filter, parameter or tab; skip checks while the browser tab is hidden (a background tab's twin never reaches firstinteractive; drop it after a 90 s guard). Do not await `getDataSourcesAsync()` on every sheet before setting status and timers: right after a reload it can stall and leave the page on 'Loading...'; cap it at 5 s.

# Evidence

A/B browser test: after a push, refreshDataAsync() still showed the old extract time while a fresh load showed the new one, reproduced on live embedded pages with pushes about once a minute; the twin-swap pages passed a pre-deploy browser test against the real BI cloud with a faked push signal (no blank, scroll kept, one viz left, click hold) and were then watched in production[^evidence]

[^evidence]: Field evidence
