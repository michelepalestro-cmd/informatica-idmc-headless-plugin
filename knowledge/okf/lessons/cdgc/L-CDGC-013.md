---
type: "IDMC Lesson"
title: "The CDGC asset and search APIs rate-limit with 429: walk them sequentially"
description: "data360 asset reads and searches answer 429 when called too fast."
tags: ["cdgc", "gotcha", "429"]
x-idmc-id: "L-CDGC-013"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CDGC asset and search APIs rate-limit with 429: walk them sequentially

data360 asset reads and searches answer 429 when called too fast. Run tree walks (Resource > Database > Schema > Table/View > Column, plus each column's classifications) one call at a time with an adaptive pace: start near 0.8 s between calls, add about 0.3 s and sleep about 15 s on each 429 (cap near 4 s), ease back slowly on success, and re-mint the JWT on 401. A Salesforce source holds the whole org schema (hundreds of objects, tens of thousands of fields), which exceeds a practical call budget, so walk only the objects you need.

# Evidence

Coverage-feed code with adaptive pacing and 429/401 handling[^evidence]

[^evidence]: Field evidence
