---
type: "IDMC Lesson"
title: "Zero-byte or twin-identical 200s on data360 are gateway artifacts, not a capability or licence verdict"
description: "On some orgs every `data360/*` and `cdmp-marketplace/*` path answers 200 with `Content-Length: 0` and no Content-Type, and a bogus twin path gets a byte-identical 200."
tags: ["cdgc", "overturned", "401"]
x-idmc-id: "L-CDGC-006"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Zero-byte or twin-identical 200s on data360 are gateway artifacts, not a capability or licence verdict

On some orgs every `data360/*` and `cdmp-marketplace/*` path answers 200 with `Content-Length: 0` and no Content-Type, and a bogus twin path gets a byte-identical 200. That proves nothing: the plane is only partially mounted (some paths 404, others zero-byte 200). Run a bogus-twin control on every data360 probe and assert on body shape. In the observed case the org held CDGC privileges, so it was a deployment question, not an entitlement ticket; `cdgc-api` of another domain answered a clean 401 to the foreign-org token, which proves that route is real elsewhere.

# Evidence

Five hypotheses tested live (verb, host, header set, entitlement, path); bogus twins identical across 9 combinations[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-130](../cdgc/L-CDGC-130.md)
