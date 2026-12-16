---
type: "IDMC Lesson"
title: "The domain label is one character and not guessable; the wrong label gives 404, IDS_085 or a foreign-org 401"
description: "Pods sit under domain labels such as `dm-us`, `dmp-us`, `dm-em`, `dm-ap`, `dm-na` and `dm-uk`; some North American orgs are on `dmp-us`, not `dm-us`."
tags: ["auth", "gotcha", "400", "401", "404", "IDS_085"]
x-idmc-id: "L-AUTH-004"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The domain label is one character and not guessable; the wrong label gives 404, IDS_085 or a foreign-org 401

Pods sit under domain labels such as `dm-us`, `dmp-us`, `dm-em`, `dm-ap`, `dm-na` and `dm-uk`; some North American orgs are on `dmp-us`, not `dm-us`. Read the label off `products[].baseApiUrl` instead of guessing it from the pod name. A URL borrowed from an org on the other label returns 404 on the platform plane, `400 IDS_085` at login, and a clean 401 on the other domain's `cdgc-api` host (the route is real; the token belongs to another org).

# Evidence

Every borrowed URL 404'd between two orgs and the other domain's cdgc-api answered 401 to a foreign-org token (2026-07-26); valid credentials gave 400 IDS_085 at the other label (2026-09-22)[^evidence]

[^evidence]: Field evidence
