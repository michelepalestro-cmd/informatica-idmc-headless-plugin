---
type: "IDMC Lesson"
title: "Roles that let one login deliver CDI, CAI, CDQ, CDGC, CLAIRE, migration and MCP work"
description: "A login that drives CDI, CAI, CDQ, CDGC governance and CLAIRE needs the Admin, Designer, Governance Administrator and CLAIRE GPT User roles; export and import additionally need the migration (export/import) and object-a…"
tags: ["auth", "recipe"]
x-idmc-id: "L-AUTH-063"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Roles that let one login deliver CDI, CAI, CDQ, CDGC, CLAIRE, migration and MCP work

A login that drives CDI, CAI, CDQ, CDGC governance and CLAIRE needs the Admin, Designer, Governance Administrator and CLAIRE GPT User roles; export and import additionally need the migration (export/import) and object-admin role. Managed MCP servers need the MCP Server and Deployed MCP Server asset privileges and the Execute and View Managed MCP Servers feature privileges, which the vendor guide says Admin and Designer hold by default (Operator can run servers but cannot create or set permissions on composite ones). Check these first in a new org.

# Evidence

Runbook prerequisite (2026-09-24); vendor MCP guide chapter 3 (2026-07-25)[^evidence]

[^evidence]: Field evidence
