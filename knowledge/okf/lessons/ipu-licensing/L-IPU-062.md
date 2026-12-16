---
type: "IDMC Lesson"
title: "Address verification at full scale was unknown spend: an IPU-metered licence with no visible meter, and a throughput that implied 10-42 days"
description: "A plan to verify over a hundred million candidate addresses on a Trial-edition org ran into three unknowns: the address verification licence was IPU-metered with no meter visible in the org, the on-agent engine ran one…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Address verification at full scale was unknown spend: an IPU-metered licence with no visible meter, and a throughput that implied 10-42 days

A plan to verify over a hundred million candidate addresses on a Trial-edition org ran into three unknowns: the address verification licence was IPU-metered with no meter visible in the org, the on-agent engine ran one function server with no preload at about 160 addresses/s (about 9.8 days nonstop, about 42 days at the scheduled cadence), and the candidate set itself was still moving. A delete in the target also reset both progress cursors, so pipelines re-verified addresses they had already done. Before a full-scale verification sweep: get the metering answer and the spend approval, tune the engine (preload, function servers), drive the sweep from 'already has a result for this input' ([L-CDI-283](../cdi/L-CDI-283.md)), and classify failed rows first so the run is not repeated ([L-DQ-129](../dq-profiling/L-DQ-129.md)).

# Evidence

160 addresses/s measured on 11-01; 550-600/s per DTM after tuning on the same agent type the same day (2026-11-01)[^evidence]

[^evidence]: Field evidence
