---
type: "IDMC Lesson"
title: "The Tableau V3 writer prints the Tableau REST session token in the mapping session log"
description: "At INFO level the Tableau V3 writer logs 'Tableau Rest Runner: User logged in.' followed by 'Session token: <token>' and the site id in clear text."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-093"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-21"}]
stale_after: "2027-02-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Tableau V3 writer prints the Tableau REST session token in the mapping session log

At INFO level the Tableau V3 writer logs 'Tableau Rest Runner: User logged in.' followed by 'Session token: <token>' and the site id in clear text. Anyone who can download the session log (GET /api/v2/activity/activityLog/<id>/sessionLog, [L-CDI-211](../cdi/L-CDI-211.md)) can reuse that session until it expires. Treat Tableau V3 session logs as secret-bearing: restrict who can read them, do not attach them to tickets unredacted, and prefer a dedicated Tableau user with publish rights only on the target project.

# Evidence

Session log of a successful publish run shows the token line (2026-10-21)[^evidence]

[^evidence]: Field evidence
