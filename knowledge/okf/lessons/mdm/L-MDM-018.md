---
type: "IDMC Lesson"
title: "The Business 360 Console My Jobs page is the ground truth that native MDM ran"
description: "Successful `<BE> MatchMerge` and reference-data ingress jobs on My Jobs (`https://<pod>-mdm.<domain>.informaticacloud.com/ui-config-app/main/jobs`) prove the entity is deployed and survivorship ran."
tags: ["mdm", "overturned"]
x-idmc-id: "L-MDM-018"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Business 360 Console My Jobs page is the ground truth that native MDM ran

Successful `<BE> MatchMerge` and reference-data ingress jobs on My Jobs (`https://<pod>-mdm.<domain>.informaticacloud.com/ui-config-app/main/jobs`) prove the entity is deployed and survivorship ran. REST 404s on record, steward and deploy routes reflected missing public routes, not an undeployed model, and headless signals (v3 objects, CDGC activity) do not show MDM runtime jobs at all. Supersedes [L-MDM-060](../mdm/L-MDM-060.md).

# Evidence

26 job rows, 23 successful, including six MatchMerge runs (2026-07-06)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-060](../mdm/L-MDM-060.md)
