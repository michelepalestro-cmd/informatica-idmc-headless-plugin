---
type: "IDMC Lesson"
title: "Where a process runs: the Cloud Server, a Secure Agent or an agent group"
description: "The process Run On property selects the Cloud Server, a specific agent or an agent group; an app connection whose `<agent/>` element is empty runs on the Cloud Server."
tags: ["cai", "law"]
x-idmc-id: "L-CAI-056"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Where a process runs: the Cloud Server, a Secure Agent or an agent group

The process Run On property selects the Cloud Server, a specific agent or an agent group; an app connection whose `<agent/>` element is empty runs on the Cloud Server. Processes that call only public cloud endpoints run on the Cloud Server and need no agent Process Server. Run on an agent when the process must reach private hosts, uses an event-based connector (run it on that connector's agent), signs with a keystore or private key, or uses the RSA encrypt/decrypt functions (key file on the agent). A Human Task step requires the Cloud Server. Run On is locked while the process is published: unpublish, change, republish.

# Evidence

4 processes served from the Cloud Server at 350-730 ms while the agent Process Server was broken (2026-09-24); Design guide p.203 and the key and encryption notes[^evidence]

[^evidence]: Field evidence
