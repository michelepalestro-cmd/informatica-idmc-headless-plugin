---
type: "IDMC Lesson"
title: "Before deleting a user, reassign their file listener associations with ChangeCallbackOwnership"
description: "The owner of a file listener association is whoever last picked the listener as source/schedule in a file ingestion task or last published the taskflow that uses it as trigger, not the listener's creator."
tags: ["org-cleanup", "gotcha"]
x-idmc-id: "L-CLEAN-037"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before deleting a user, reassign their file listener associations with ChangeCallbackOwnership

The owner of a file listener association is whoever last picked the listener as source/schedule in a file ingestion task or last published the taskflow that uses it as trigger, not the listener's creator. That user's account cannot be deleted until the associations move: `POST <serverUrl>/mftsaas/api/v1/ChangeCallbackOwnership` {"currentOwner":"<userId>","newOwner":"<userId>"} (IDS-SESSION-ID). Add this to any user-offboarding or org-cleanup runbook ahead of DELETE /public/core/v3/users/<id>.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
