---
type: "IDMC Lesson"
title: "Deep-link a master record into the MDM UI: /ui-x360-app/app/<app>/public/<be>/<businessId>"
description: "`https://<mdm UI host>/ui-x360-app/app/<c360|p360|s360|mde>/public/<businessEntity>/<businessId>` opens the record page in the business application for a user with a valid session and access to the record; the link stay…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-117"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Deep-link a master record into the MDM UI: /ui-x360-app/app/<app>/public/<be>/<businessId>

`https://<mdm UI host>/ui-x360-app/app/<c360|p360|s360|mde>/public/<businessEntity>/<businessId>` opens the record page in the business application for a user with a valid session and access to the record; the link stays valid until the record is purged. Use it in reports, alerts and steward tickets instead of copying data out.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
