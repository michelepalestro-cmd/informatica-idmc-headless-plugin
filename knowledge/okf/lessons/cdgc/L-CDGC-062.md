---
type: "IDMC Lesson"
title: "CLAIRE-generated classifications are not the built-in Data Element Classifications"
description: "CLAIRE generates custom classifications, often one per column name (e.g."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE-generated classifications are not the built-in Data Element Classifications

CLAIRE generates custom classifications, often one per column name (e.g. "Booking Identifier"), that do not map to the roughly 230 built-in Data Element Classifications (regulatory PII such as passport, tax id and IBAN, plus Email, Name, Gender, Address). Promote only exact matches; bulk-promoting business-name classes as PII corrupts governance. A wrong promotion was reverted with curationStatus REJECTED.

# Evidence

Thousands of generated classes vs about 230 built-in targets; 4 exact matches; one wrong promotion reverted[^evidence]

[^evidence]: Field evidence
