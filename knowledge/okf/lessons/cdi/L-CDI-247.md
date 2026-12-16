---
type: "IDMC Lesson"
title: "CDQ deduplicate/decision transformations do not run on the Informatica Cloud Hosted Agent: libIDQDecisionZTransform.so"
description: "Mapping tasks that embed CDQ Deduplicate or decision-type DQ assets failed on the hosted runtime with \"EP_13236 Could not open the following dll: [libIDQDecisionZTransform.so]."
tags: ["cdi", "wall", "EP_13236"]
x-idmc-id: "L-CDI-247"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDQ deduplicate/decision transformations do not run on the Informatica Cloud Hosted Agent: libIDQDecisionZTransform.so

Mapping tasks that embed CDQ Deduplicate or decision-type DQ assets failed on the hosted runtime with "EP_13236 Could not open the following dll: [libIDQDecisionZTransform.so]. ... cannot open shared object file: No such file or directory" (the DTM terminated, 0 rows). Plain Rule Specification transformations did run there. Bind the dedupe/decision tasks to a Secure Agent that has the Data Quality service; they then ran with the same row counts as before the move. Newer evidence: [L-CDI-279](../cdi/L-CDI-279.md).

# Evidence

Cutover runs failed with the quoted error; the same tasks succeeded on a Secure Agent from the next run on (2026-10-16)[^evidence]

[^evidence]: Field evidence
