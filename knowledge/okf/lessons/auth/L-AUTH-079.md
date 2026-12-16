---
type: "IDMC Lesson"
title: "The Data Profiling routes are SPA-session-only and not scriptable"
description: "July records called the profiling service an SPA session plane whose `IDS-SESSION-ID` is injected by the browser (a plain `INFA-SESSION-ID` GET returned login HTML)."
tags: ["auth", "wall"]
x-idmc-id: "L-AUTH-079"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/auth/L-AUTH-026.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Data Profiling routes are SPA-session-only and not scriptable

July records called the profiling service an SPA session plane whose `IDS-SESSION-ID` is injected by the browser (a plain `INFA-SESSION-ID` GET returned login HTML). September calls with `IDS-SESSION-ID` created, ran and polled profiles headless. Was believed 2026-07-09 to 2026-09-23; overturned by [L-AUTH-026](../auth/L-AUTH-026.md).

# Evidence

July route table and status decoder (2026-07-09 to 07-26)[^evidence]

[^evidence]: Field evidence
