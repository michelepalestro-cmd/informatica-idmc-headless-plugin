---
type: "IDMC Lesson"
title: "An empty text field of a flat file arrives as NULL, so x='' is false in a mapping expression"
description: "A test such as IIF(state<>'' AND state<>other, ...) gives NULL, not false, for an empty field, and the whole result goes wrong without an error."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-340"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An empty text field of a flat file arrives as NULL, so x='' is false in a mapping expression

A test such as IIF(state<>'' AND state<>other, ...) gives NULL, not false, for an empty field, and the whole result goes wrong without an error. Test ISNULL(x) first, or turn it into '' in an early expression. Compare every row of the mapping with separately written code: the job itself ends as a success.

# Evidence

9,952 of 20,044 rows equal before the change, 20,044 of 20,044 after (2026-12-25)[^evidence]

[^evidence]: Field evidence
