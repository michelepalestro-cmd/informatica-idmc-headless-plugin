---
type: "IDMC Lesson"
title: "MDM writes: PATCH takes a JSON-Patch array, restore uses _operationType=restore with {}, writes answer approvalRequired"
description: "`PATCH .../entity/<be>/<businessId>?sourceSystem=<src>[&_resolveCrosswalk=true]` takes `[{\"op\":\"add|replace|remove\",\"path\":\"<field>\",\"value\":...}]` (for a repeating field group the path names the entry's internal id); a…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-114"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM writes: PATCH takes a JSON-Patch array, restore uses _operationType=restore with {}, writes answer approvalRequired

`PATCH .../entity/<be>/<businessId>?sourceSystem=<src>[&_resolveCrosswalk=true]` takes `[{"op":"add|replace|remove","path":"<field>","value":...}]` (for a repeating field group the path names the entry's internal id); a PATCH on a merged-away business id updates the surviving master. `PUT .../entity/<be>/<businessId>?sourceSystem=<src>` replaces the record; a deleted master must first be restored with `PUT .../entity/<be>/<businessId>?sourceSystem=<src>&_operationType=restore` and the body `{}`, which works only if one source record is still active. PUT, PATCH, DELETE and restore return 200 `{"approvalRequired":true|false}`, so a true means nothing changed yet. `_resolveCrosswalk=true` standardizes picklist codes through the source system's crosswalk. Refines [L-MDM-094](../mdm/L-MDM-094.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
