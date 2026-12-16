---
type: "IDMC Lesson"
title: "Limit one user to one project: a view-and-run role, a group, and object permissions on everything else for everyone else"
description: "Role privileges cap what a user can do; object permissions cap which objects the user sees."
tags: ["auth", "pattern"]
x-idmc-id: "L-AUTH-091"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Limit one user to one project: a view-and-run role, a group, and object permissions on everything else for everyone else

Role privileges cap what a user can do; object permissions cap which objects the user sees. (1) Build a custom role from the view and execute privileges of the system roles Data Integration Task Executor and Monitor (DI, DQ, Profile and Monitor services plus Admin view.project, view.folder, view.connection, view.agent, view.agent.group; no schedule, CAI, catalog, MDM, Marketplace or CLAIRE privileges) and a group that holds it. (2) On every other project, connection and runtime environment, add entries with all five permissions for every other group, every other named user and the CAI anonymous user, which keeps everyone else's access as it was. (3) Remove the user's other groups and direct roles and add the new group. Leave the target project, its connections and its runtime environments without entries (the role already limits the user to view and run there). Installed-app projects (MDM) and system content can stay open when the role cannot list their asset types; restrict only the viewable assets inside them. Snapshot users, groups and every list first, and log each entry id for the undo.

# Evidence

applied on an org with 27 projects, 58 connections and 4 runtime environments: 81 objects x 12 principals, read back; undo = DELETE of the logged entry ids plus the role and group writes (2026-10-13)[^evidence]

[^evidence]: Field evidence
