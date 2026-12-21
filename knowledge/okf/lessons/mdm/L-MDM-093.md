---
type: "IDMC Lesson"
title: "Business-entity metadata read: GET <mdm host>/metadata/api/v2/objects/<businessEntity>"
description: "The desktop client reads entity relationships from `GET https://<pod>-mdm.<domain>.informaticacloud.com/metadata/api/v2/objects/<businessEntity>` (`IDS-SESSION-ID`), looking for `relationships`, `links` or `businessEnti…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-093"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Business-entity metadata read: GET <mdm host>/metadata/api/v2/objects/<businessEntity>

The desktop client reads entity relationships from `GET https://<pod>-mdm.<domain>.informaticacloud.com/metadata/api/v2/objects/<businessEntity>` (`IDS-SESSION-ID`), looking for `relationships`, `links` or `businessEntityRelationships` arrays with `to`/`target`/`businessEntity` and `label`/`name`. The parser tries several key names, so the exact response shape is unconfirmed. The README still says there is no general metadata API and uses the export package as the model.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
