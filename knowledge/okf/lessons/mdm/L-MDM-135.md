---
type: "IDMC Lesson"
title: "Importing an MDM entity or enrichment package can end in a bare 'Internal error': save the object through the metadata API instead"
description: "A v3 package import of a plain-id entity and of an enrichment group ended in `Internal error` with no field named."
tags: ["mdm", "error"]
x-idmc-id: "L-MDM-135"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Importing an MDM entity or enrichment package can end in a bare 'Internal error': save the object through the metadata API instead

A v3 package import of a plain-id entity and of an enrichment group ended in `Internal error` with no field named. Posting the same payload to `/metadata/api/v2/objects/<type>` ([L-MDM-132](../mdm/L-MDM-132.md)) either saved it or listed each fault by field. Two faults seen that way: an empty `ownerRole`, which must be left out, and an enrichment `version` other than 2.

# Evidence

Same payload refused by the import and saved through the metadata API (2026-12-23)[^evidence]

[^evidence]: Field evidence
