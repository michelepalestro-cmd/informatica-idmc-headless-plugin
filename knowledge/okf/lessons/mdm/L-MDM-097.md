---
type: "IDMC Lesson"
title: "MDM SaaS: publish the match model before loading any record"
description: "Match keys are generated at load time only, so a record loaded before the match model is Published has no keys and never matches."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-097"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS: publish the match model before loading any record

Match keys are generated at load time only, so a record loaded before the match model is Published has no keys and never matches. Recovery is Publish and Regenerate Match Keys, a background re-index across all records (minutes on an empty entity, hours at volume). On a first publish of an empty entity choose plain Publish; the regenerate option only adds a 'Regenerate Match Keys' job in My Jobs.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
