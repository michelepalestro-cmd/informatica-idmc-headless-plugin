---
type: "IDMC Lesson"
title: "Trial and embedded sub-orgs accrue zero billed IPU even when jobs run"
description: "A sub-org on a trial or embedded model ran a daily 22-mapping pipeline successfully while the metering export stayed header-only (0 records, IPU total 0.0)."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-023"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Trial and embedded sub-orgs accrue zero billed IPU even when jobs run

A sub-org on a trial or embedded model ran a daily 22-mapping pipeline successfully while the metering export stayed header-only (0 records, IPU total 0.0). A $0 cost verdict from such an org is trial-conditional; the real rate is only in the Order. Check the org type and entitlement model before expecting non-zero IPUs, and estimate with a labelled proxy meanwhile ([L-IPU-024](../ipu-licensing/L-IPU-024.md)).

# Evidence

0-row metering CSV with successful runs (2026-07-04 to 2026-07-09)[^evidence]

[^evidence]: Field evidence
