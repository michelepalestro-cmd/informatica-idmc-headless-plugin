---
type: "IDMC Lesson"
title: "A previous-row comparison after a Sorter did not mark repeats on the runtime: decide ties set-wise with a ranking lookup"
description: "Do not rely on comparing a row with the previous row to break ties between groups."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-258"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A previous-row comparison after a Sorter did not mark repeats on the runtime: decide ties set-wise with a ranking lookup

Do not rely on comparing a row with the previous row to break ties between groups. Compute the winner per contested value in the warehouse instead: a query lookup `SELECT K, W FROM (SELECT K, GROUP_KEY AS W, ROW_NUMBER() OVER (PARTITION BY K ORDER BY <size> DESC, GROUP_KEY) AS RN, COUNT(*) OVER (PARTITION BY K) AS C FROM (...)) WHERE RN = 1 AND C > 1`, then `IIF(NOT ISNULL(:LKP.<winner>(K)) AND :LKP.<winner>(K) <> GROUP_KEY, <new value>, K)`. Only contested keys are cached, so the lookup stays small. A running counter variable is still fine for numbering.

# Evidence

Sorter on the claimed value, then an Expression with v_taken = (value = v_last) followed by v_last = value: 43 groups claiming one value all kept it, while a running counter (v_seq = v_seq + v_new) in the same Expression incremented correctly; a query lookup ranking with ROW_NUMBER fixed it (2026-10-29)[^evidence]

[^evidence]: Field evidence
