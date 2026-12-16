---
type: "IDMC Lesson"
title: "Export every entity's records to JSON before deleting an MDM installation"
description: "Deleting MDM content (the 360 projects, business entities, reference entities) removes business records, not just design assets."
tags: ["mdm", "process"]
x-idmc-id: "L-MDM-030"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export every entity's records to JSON before deleting an MDM installation

Deleting MDM content (the 360 projects, business entities, reference entities) removes business records, not just design assets. First export the records of each entity with the search API as a union of queries ([L-MDM-025](../mdm/L-MDM-025.md)), then v3-export the MDM design objects, then delete item by item and list anything the MDM service refuses instead of forcing it. Keep entities that live assets still use (for example an address-verifier entity).

# Evidence

four entities exported to JSON before a cleanup (2026-09-28); the outcome of the MDM deletion itself is not recorded[^evidence]

[^evidence]: Field evidence
