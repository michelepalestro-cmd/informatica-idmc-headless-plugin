---
type: "IDMC Lesson"
title: "Serverless runtime trades IPUs for operations; a Secure Agent has no runtime-hour charge"
description: "A Secure Agent carries no IPU charge for being up (jobs on it still meter their compute hours, and you pay for the host)."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-013"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Serverless runtime trades IPUs for operations; a Secure Agent has no runtime-hour charge

A Secure Agent carries no IPU charge for being up (jobs on it still meter their compute hours, and you pay for the host). Serverless and Advanced Serverless variants cost more IPUs per unit (for example DI 0.16 -> 0.28 per compute hour) and serverless runtime environments bill per runtime-hour; they also cannot reach private data outside their own cloud account.

# Evidence

Vendor runtime docs (2026-07-26); CPDS matrix[^evidence]

[^evidence]: Field evidence
