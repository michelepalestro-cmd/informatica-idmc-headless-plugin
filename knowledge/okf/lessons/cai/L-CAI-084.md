---
type: "IDMC Lesson"
title: "CAI is the real-time leg: about 0.2-2 s from an application call to a SaaS record"
description: "Measured from the application call through a CAI process to a Salesforce record: 0.2-2 s (932 ms on a clean run; a contact-upsert process later averaged 1.37-1.43 s round trip, fastest 0.59-0.97 s, and application inser…"
tags: ["cai", "perf", "500"]
x-idmc-id: "L-CAI-084"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI is the real-time leg: about 0.2-2 s from an application call to a SaaS record

Measured from the application call through a CAI process to a Salesforce record: 0.2-2 s (932 ms on a clean run; a contact-upsert process later averaged 1.37-1.43 s round trip, fastest 0.59-0.97 s, and application insert to CRM record averaged 1.9 s), against minutes for batch mapping lanes and 15-35 s for CDC into a warehouse. Inline decision processes on the Cloud Server answered in about 270-730 ms early on and averaged 77-114 ms later (fastest 41 ms; p50 266 ms over a week). Report averages over successful calls only: 27 failures ('500 after 4 attempts' while the CRM was full) pulled one average from about 1,130 ms to about 810 ms ([L-METHOD-049](../claude-method/L-METHOD-049.md)).

# Evidence

Measured runs (2026-09-24 to 2026-09-29); per-call rows over 24 h windows and 7 days of the process call log (2026-10-01 to 2026-10-03)[^evidence]

[^evidence]: Field evidence
