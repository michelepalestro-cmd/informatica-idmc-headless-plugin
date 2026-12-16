---
type: "IDMC Lesson"
title: "Governance-as-code for policies and PII inventories"
description: "When native policy or classification writes are walled, publish governance as versioned files: a policy catalog (name, legal basis, mandated control, enforcement, owner) linked to datasets through the PII classification…"
tags: ["cdgc", "workaround"]
x-idmc-id: "L-CDGC-068"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Governance-as-code for policies and PII inventories

When native policy or classification writes are walled, publish governance as versioned files: a policy catalog (name, legal basis, mandated control, enforcement, owner) linked to datasets through the PII classification, and a PII data-entity inventory built from the CLAIRE catalog export plus a live schema pass (the catalog reflects only the last scan; a schema pass found tables and columns it missed). Bind protection to classification tags rather than raw columns so new columns inherit it, and test with assertions (every PII entity governed, every link points at a real policy).

# Evidence

Assertion suites passed; the schema pass caught 24 columns the catalog lacked[^evidence]

[^evidence]: Field evidence
