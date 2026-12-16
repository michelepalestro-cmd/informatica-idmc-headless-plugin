---
type: "IDMC Lesson"
title: "v3 objects rows carry sourceControl and customAttributes (CAI publication) blocks"
description: "`GET /public/core/v3/objects` entries can include `sourceControl` {`sourceControlled`, `checkedOutBy`, `checkedOutTime`, `hash`, `lastCheckinBy`, `lastCheckinTime`, `lastPullTime`} and, for Application Integration asset…"
tags: ["migration", "fact"]
x-idmc-id: "L-MIG-107"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 objects rows carry sourceControl and customAttributes (CAI publication) blocks

`GET /public/core/v3/objects` entries can include `sourceControl` {`sourceControlled`, `checkedOutBy`, `checkedOutTime`, `hash`, `lastCheckinBy`, `lastCheckinTime`, `lastPullTime`} and, for Application Integration assets, `customAttributes` {`publishedBy`, `publicationDate`}, besides `id`, `path`, `type`, `description`, `updatedBy`, `updateTime`, `tags`. Use them to find checked-out assets before an OVERWRITE import and to see when a CAI asset was last published without calling the -cai host. The references API names its fields differently: `documentType` and `lastUpdatedTime`, and `appContextId` is usually null (dedupe on `id`).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
