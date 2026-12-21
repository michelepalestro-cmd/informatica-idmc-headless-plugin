---
type: "IDMC Lesson"
title: "CDQ cleanse, deduplicate and decision transformations do not run on the Informatica Cloud Hosted Agent (EP_13236 libIDQTokenStandardiserZTransform.so / libIDQDecisionZTransform.so); rule specifications do"
description: "Extends L-CDI-247, which covered deduplicate and decision steps (libIDQDecisionZTransform.so), to cleanse."
tags: ["cdi", "gotcha", "EP_13236"]
x-idmc-id: "L-CDI-279"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDQ cleanse, deduplicate and decision transformations do not run on the Informatica Cloud Hosted Agent (EP_13236 libIDQTokenStandardiserZTransform.so / libIDQDecisionZTransform.so); rule specifications do

Extends [L-CDI-247](../cdi/L-CDI-247.md), which covered deduplicate and decision steps (libIDQDecisionZTransform.so), to cleanse. A mapping task with a CDQ cleanse asset (remove spaces, convert case) failed on the hosted runtime with EP_13236 'Could not open the following dll: [libIDQTokenStandardiserZTransform.so]': the hosted Data Integration Server lacks the Data Quality engine libraries. Rule Specification transformations in the same project ran on the hosted runtime. Keep cleanse, deduplicate and decision steps in their own small mappings, bound to a Secure Agent with the Data Quality service ([L-AGENT-103](../agent/L-AGENT-103.md)). Leave memory-heavy flows such as big aggregations on the hosted runtime, because a small agent can run out of memory on them ([L-CDI-260](../cdi/L-CDI-260.md)). Refines [L-CDI-247](../cdi/L-CDI-247.md).

# Evidence

cleanse mappings failed on the hosted runtime with the quoted library and ran on a Linux Secure Agent; 9 rule specifications ran on the hosted runtime (2026-10-28)[^evidence]

[^evidence]: Field evidence
