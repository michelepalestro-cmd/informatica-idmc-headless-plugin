---
type: "IDMC Lesson"
title: "Fact-check every product-comparison claim against current vendor docs before it ships: a first draft from model knowledge had 8 of 31 claims wrong"
description: "A technical comparison of IDMC with a cloud ETL service, written first from model knowledge, had 8 of 31 claims wrong after a doc check (connector counts, which CDC sources are log-based, an activity limit, external vau…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-157"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-13"}]
stale_after: "2027-03-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fact-check every product-comparison claim against current vendor docs before it ships: a first draft from model knowledge had 8 of 31 claims wrong

A technical comparison of IDMC with a cloud ETL service, written first from model knowledge, had 8 of 31 claims wrong after a doc check (connector counts, which CDC sources are log-based, an activity limit, external vault support, masking features), and it missed that the competitor's catalog and data-quality product was being retired. Add a Fact Check tab that lists each claim with its status (confirmed, corrected, unverified), its source, and whether it comes from vendor docs or your own lab runs. Read the live deployment rather than inferring what is configured. Refines [L-METHOD-145](../claude-method/L-METHOD-145.md).

# Evidence

31 claims: 19 confirmed, 8 corrected, 1 added, 2 unverified, 1 lab-only (2026-11-13)[^evidence]

[^evidence]: Field evidence
