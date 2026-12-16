---
type: "IDMC Lesson"
title: "MDM SaaS Match and Merge job: phases and the 'Skip grouping potential matches' trap"
description: "Create the job under New > Jobs > Match and Merge with process MDMMatchMerge, the entity, match model and version."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-108"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS Match and Merge job: phases and the 'Skip grouping potential matches' trap

Create the job under New > Jobs > Match and Merge with process MDMMatchMerge, the entity, match model and version. Leave 'Skip grouping potential matches' unchecked: checked, borderline matches are silently skipped instead of queued for steward review. Phases in My Jobs: Lock the Job, Match, Merge, Index for Search, Group Potential Matches, Release the Job; Warning is completed-with-issues, not failure. Refines [L-MDM-036](../mdm/L-MDM-036.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
