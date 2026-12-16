---
type: "IDMC Lesson"
title: "Connection names refuse parentheses: APP_10500; letters, digits, spaces and _ . + - , are accepted"
description: "Creating a CDI connection named like '<system> (catalog)' failed with APP_10500; the allowed characters are letters, digits, spaces and `_ ."
tags: ["connections", "error", "APP_10500", "FRS_082"]
x-idmc-id: "L-CONN-124"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connection names refuse parentheses: APP_10500; letters, digits, spaces and _ . + - , are accepted

Creating a CDI connection named like '<system> (catalog)' failed with APP_10500; the allowed characters are letters, digits, spaces and `_ . + - ,`. Use a suffix such as '<system> - catalog'. Other object types have their own lists (FRS renames refuse '()' with FRS_082, [L-MIG-080](../migration/L-MIG-080.md); v3 projects refuse '/' and others, [L-MIG-078](../migration/L-MIG-078.md)), so normalise names to letters, digits, spaces and hyphens across connections, projects and assets.

# Evidence

APP_10500 on create; the hyphenated name created and tested 200 (2026-10-16)[^evidence]

[^evidence]: Field evidence
