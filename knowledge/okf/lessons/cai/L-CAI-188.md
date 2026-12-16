---
type: "IDMC Lesson"
title: "Recommended CAI engine monitor thresholds on Secure Agents"
description: "One field configuration of the Application Integration Console monitors on agents uses: Faulted/Faulting processes count >= 50 (Warning); Dispatch Service message rejected count >= 1 (Warning); Process count exceeded >=…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-188"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Recommended CAI engine monitor thresholds on Secure Agents

One field configuration of the Application Integration Console monitors on agents uses: Faulted/Faulting processes count >= 50 (Warning); Dispatch Service message rejected count >= 1 (Warning); Process count exceeded >= 1 (Warning); Time to obtain plan average >= 5000 ms (Warning); Time to save process average >= 5000 ms (Error); Time to execute XQuery max >= 10000 ms (Warning); Work manager work start delay average >= 5000 ms; Critical storage exceptions count >= 1; Slow XQuery expressions count >= 1. Enable the engine email service and the Fault and Monitoring alert services together with these.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
