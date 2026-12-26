---
type: "IDMC Lesson"
title: "Bulk export out of MDM SaaS: an Egress job around a mapping with a Business 360 FEP source"
description: "Build a mapping whose source is the FEP connector on the entity (with the jobInstanceId in-out parameter), wrap it in a taskflow, publish Informatica's MDMEgress process, create a job definition on template b360.egress.…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-151"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bulk export out of MDM SaaS: an Egress job around a mapping with a Business 360 FEP source

Build a mapping whose source is the FEP connector on the entity (with the jobInstanceId in-out parameter), wrap it in a taskflow, publish Informatica's MDMEgress process, create a job definition on template b360.egress.etl (TARGET_ENTITY, TASKFLOWS) and start it with POST job/public/api/v1/jobInstance/Egress. Run alone, the mapping task fails with 'Invalid/Default JobInstanceId'. Steps are Stage, then Extract.

# Evidence

276,222 records to a flat file in 312 s, 0 failed; 2,082 sampled values equal to the record API (2026-12-24). Root fields only; field groups not tested[^evidence]

[^evidence]: Field evidence
