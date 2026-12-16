---
type: "IDMC Lesson"
title: "Two runtime environments in one org share every org-scoped object; isolation needs a second org"
description: "Catalog configuration, glossary, classifications, DQ rules, the MDM model and roles are org-scoped, so two runtime environments in one org share them by construction and there is nothing to mirror."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-053"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two runtime environments in one org share every org-scoped object; isolation needs a second org

Catalog configuration, glossary, classifications, DQ rules, the MDM model and roles are org-scoped, so two runtime environments in one org share them by construction and there is nothing to mirror. Only RE-bound or duplicated objects can drift: agent versions, connections per environment (often name-mapped) and the mapping-task set. True isolation between environments needs a second IDMC org, which is a purchase.

# Evidence

Parity checks between two environments in one org reported in_parity (2026-07-06)[^evidence]

[^evidence]: Field evidence
