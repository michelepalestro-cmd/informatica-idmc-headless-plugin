---
type: "IDMC Lesson"
title: "Cloud-published processes run on the <pod>-cai runtime, not on an agent's Process Server"
description: "Processes published to the Cloud Server run on `<pod>-cai`; a Secure Agent's local process engine, and its embedded database, are not involved, so run history read on the agent shows 0 for them."
tags: ["cai", "overturned", "403"]
x-idmc-id: "L-CAI-042"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-07"}]
stale_after: "2026-11-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cloud-published processes run on the <pod>-cai runtime, not on an agent's Process Server

Processes published to the Cloud Server run on `<pod>-cai`; a Secure Agent's local process engine, and its embedded database, are not involved, so run history read on the agent shows 0 for them. `GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/rt` lists what is deployed, and a 403 on some processes is their access list, not a license problem. Supersedes [L-CAI-110](../cai/L-CAI-110.md).

# Evidence

54 deployed services listed and a live 200 invoke; a wrong field returned 400 (2026-07-07)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-110](../cai/L-CAI-110.md)
