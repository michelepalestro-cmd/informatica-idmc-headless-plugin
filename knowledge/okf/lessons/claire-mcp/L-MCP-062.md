---
type: "IDMC Lesson"
title: "CLAIRE GPT's index lags new and rescanned sources by hours"
description: "Assets created at 06:23 became answerable around 09:00, and assets created at 19:00 were still missing at 20:30."
tags: ["claire-mcp", "perf"]
x-idmc-id: "L-MCP-062"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT's index lags new and rescanned sources by hours

Assets created at 06:23 became answerable around 09:00, and assets created at 19:00 were still missing at 20:30. About 30 minutes after fresh scans (Lineage Discovery and auto-accept COMPLETED), glossary and PII questions passed while lineage and NL-to-SQL still failed, probably index lag. Plan around the lag, and gate any switch that depends on CLAIRE on a passing retest.

# Evidence

Observed answerability times (2026-09-24); a parity retest (2026-09-29)[^evidence]

[^evidence]: Field evidence
