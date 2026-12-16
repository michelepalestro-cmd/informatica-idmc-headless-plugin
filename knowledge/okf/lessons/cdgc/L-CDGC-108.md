---
type: "IDMC Lesson"
title: "Build deterministic fallbacks for CLAIRE GPT skills that have no REST"
description: "CLAIRE GPT chat has no REST chat API on the probed orgs (it was driven through the web UI), so for demos and checks build deterministic, credit-free fallbacks over the live catalog and warehouse: discovery through `POST…"
tags: ["cdgc", "decision"]
x-idmc-id: "L-CDGC-108"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build deterministic fallbacks for CLAIRE GPT skills that have no REST

CLAIRE GPT chat has no REST chat API on the probed orgs (it was driven through the web UI), so for demos and checks build deterministic, credit-free fallbacks over the live catalog and warehouse: discovery through `POST /data360/search/api/v1/search`, NL-to-SQL through a curated intent matcher with pre-validated queries, and document research through curated pointers to proven API mechanics. Validate the native CLAIRE answers against these once they run.

# Evidence

Harness passed 3 of 3 skills; answers matched live warehouse queries[^evidence]

[^evidence]: Field evidence
