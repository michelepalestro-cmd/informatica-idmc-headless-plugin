---
type: "IDMC Lesson"
title: "Object permissions over REST: read, add and remove access-control entries on projects, assets, connections and runtime environments"
description: "`GET /saas/public/core/v3/objects/<frsId>/permissions` returns the object's access-control list; `[]` means no restriction (anyone whose roles allow the type)."
tags: ["auth", "recipe", "400"]
x-idmc-id: "L-AUTH-089"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Object permissions over REST: read, add and remove access-control entries on projects, assets, connections and runtime environments

`GET /saas/public/core/v3/objects/<frsId>/permissions` returns the object's access-control list; `[]` means no restriction (anyone whose roles allow the type). `POST` to the same path with `{"principal":{"type":"USER"|"GROUP","name":"<user name or group name>"},"permissions":{"read":true,"update":true,"delete":true,"execute":true,"changePermission":true}}` returns 201 and a list holding the new entry with its `id`; the same principal given by `id` instead of `name` gets a bare 400 V3API_007. `DELETE .../permissions/<entryId>` returns 204. Connections and runtime environments take their v2 `federatedId`; a catalog-source UUID is refused with 400 V3API_AccessControlError_001. The first entry restricts the object to the listed principals, so add the owner first, and list the CAI anonymous user too or CAI processes cannot run the restricted tasks (vendor Asset Management guide). An empty body names the missing parts (`principal`, then `permission`). Writes took about one second each.

# Evidence

201 + read-back + 204 on a probe connection; 972 entries written on 81 objects (projects, assets, connections, runtime environments) and read back (2026-10-13)[^evidence]

[^evidence]: Field evidence
