---
type: "IDMC Lesson"
title: "Before renaming or retiring a database user, find every IDMC connection that logs in as it"
description: "A shared database role is often used by several IDMC connections, plus CDC tasks, BI tools and backups."
tags: ["connections", "law"]
x-idmc-id: "L-CONN-011"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before renaming or retiring a database user, find every IDMC connection that logs in as it

A shared database role is often used by several IDMC connections, plus CDC tasks, BI tools and backups. When it is renamed or retired, every connection still logging in as the old user fails at run time, and every dependent task and taskflow fails each cycle ('password authentication failed for user <old>'). List all connections whose `userName` is the old role (not only the one named after the app), update them in the same window with the password re-supplied, and run a health watcher that alerts on state changes.

# Evidence

One connection missed for 6 hours; lanes green again after the update (2026-09-26)[^evidence]

[^evidence]: Field evidence
