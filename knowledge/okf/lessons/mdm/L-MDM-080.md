---
type: "IDMC Lesson"
title: "Reconcile a data dictionary against the live schema in both directions, and check the change plan before retiring a definition"
description: "A dictionary audit found 457 definitions for a table that did not exist and 10 for columns missing from the live table."
tags: ["mdm", "pattern", "457"]
x-idmc-id: "L-MDM-080"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reconcile a data dictionary against the live schema in both directions, and check the change plan before retiring a definition

A dictionary audit found 457 definitions for a table that did not exist and 10 for columns missing from the live table. The 457, plus 5 of the 10, belonged to a planned rename and a finished table waiting to be swapped in. Retiring them would have broken the cutover. Only 5 definitions had no live or planned column. Reconcile both ways (live columns without a definition, definitions without a live column), tie every definition for a not-yet-live object to a named change, and close the vocabularies. The same audit found one severity concept spelled five ways (hard, error, soft, info, transform) and 5 rule ids defined more than once.

# Evidence

Dictionary of over a million current entries: 457 + 10 definitions without a live column, of which 462 were planned; tens of thousands of unresolved source mappings (2026-11-02)[^evidence]

[^evidence]: Field evidence
