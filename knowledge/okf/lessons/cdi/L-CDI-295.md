---
type: "IDMC Lesson"
title: "Lineage stamps can be checked as data: a rule that rejects anything but a real 20-character IDMC object id found most rows written outside IDMC"
description: "Rows written by scripts or native SQL steps carried lineage stamps such as `native:<step>` or a `<org>17PENDING00000` placeholder in their mapping-id / task-id columns."
tags: ["cdi", "workaround"]
x-idmc-id: "L-CDI-295"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-11-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-04"}]
stale_after: "2027-03-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Lineage stamps can be checked as data: a rule that rejects anything but a real 20-character IDMC object id found most rows written outside IDMC

Rows written by scripts or native SQL steps carried lineage stamps such as `native:<step>` or a `<org>17PENDING00000` placeholder in their mapping-id / task-id columns. A rule specification that answers VALID only for a real 20-character IDMC object id (and blank) and INVALID for `native:...` and PENDING placeholders, bound to those columns in every profile, turned 'is this table really built by IDMC' into a pass rate: 76.9 % of gold rows and 48.5 % of staging rows were not backed by an IDMC object, and 72.1 % of dictionary rows carried the placeholder. Fix by moving those steps into IDMC mappings or recording the real ids; re-run the profile to show movement. Refines [L-METHOD-043](../claude-method/L-METHOD-043.md).

# Evidence

Lineage rule mean pass 59.4 % across 8 columns; gold task-id check 23.14 % (2026-11-04)[^evidence]

[^evidence]: Field evidence
