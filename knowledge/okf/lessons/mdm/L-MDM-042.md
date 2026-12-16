---
type: "IDMC Lesson"
title: "Check fuzzy thresholds and numeric survivorship claims with real numbers"
description: "Name similarity is weaker than it looks: Jaro-Winkler for nickname pairs such as Bob/Robert is about 0.69, far below a 0.92 threshold, so a rule needs another signal (exact normalized phone, exact surname token, a nickn…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-042"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-15"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-15"}]
stale_after: "2026-12-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check fuzzy thresholds and numeric survivorship claims with real numbers

Name similarity is weaker than it looks: Jaro-Winkler for nickname pairs such as Bob/Robert is about 0.69, far below a 0.92 threshold, so a rule needs another signal (exact normalized phone, exact surname token, a nickname map). For numeric survivorship over duplicates, SUM double-counts the duplicate's value; use MAX or a consolidated value.

# Evidence

computed JW 0.69; SUM gave 6,400 instead of 2,100 in a 10-row ledger (2026-08-15)[^evidence]

[^evidence]: Field evidence
