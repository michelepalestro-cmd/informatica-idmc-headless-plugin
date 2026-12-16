---
type: "IDMC Lesson"
title: "Data Integration taskflows publish on the pod host (baseApiUrl minus /saas), not on <pod>-cai; never mix them with CAI assets in one batch"
description: "Per the vendor KB 'HOW-TO: Publish a task flow using Rest API in CDI', `.TASKFLOW.xml` assets are published with `POST https://<pod>.<domain>.informaticacloud.com/active-bpel/asset/v1/publish` (the login `baseApiUrl` wi…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-164"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Integration taskflows publish on the pod host (baseApiUrl minus /saas), not on <pod>-cai; never mix them with CAI assets in one batch

Per the vendor KB 'HOW-TO: Publish a task flow using Rest API in CDI', `.TASKFLOW.xml` assets are published with `POST https://<pod>.<domain>.informaticacloud.com/active-bpel/asset/v1/publish` (the login `baseApiUrl` with the `/saas` path removed), same JSON:API body and headers; processes, guides, connections and connectors go to `https://<pod>-cai.<domain>...`. A batch that mixes TaskFlows and CAI assets sent to the -cai host fails the TaskFlow items with `AvrEntryNotFoundFault`. Split every publish/unpublish list into homogeneous CAI and TASKFLOW batches (each at most 199), publish CAI first and TaskFlows last, unpublish in the reverse order, and poll each job on the host that accepted it. Refines [L-CAI-093](../cai/L-CAI-093.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
