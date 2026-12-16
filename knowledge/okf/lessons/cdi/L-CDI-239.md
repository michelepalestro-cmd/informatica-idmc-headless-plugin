---
type: "IDMC Lesson"
title: "A reset step inside IDMC: a 3-transformation mapping whose Snowflake target runs CALL <procedure>() as its presql"
description: "Source `SELECT 1` -> Expression (run id, SESSSTARTTIME) -> target: a small log table, with the writer runtime attribute `presql` (and display 'Pre SQL') = `CALL <db>.<schema>.<RESET_PROC>()` (KB L-CONN-106: the Snowflak…"
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-239"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A reset step inside IDMC: a 3-transformation mapping whose Snowflake target runs CALL <procedure>() as its presql

Source `SELECT 1` -> Expression (run id, SESSSTARTTIME) -> target: a small log table, with the writer runtime attribute `presql` (and display 'Pre SQL') = `CALL <db>.<schema>.<RESET_PROC>()` (KB [L-CONN-106](../connections/L-CONN-106.md): the Snowflake writer only runs SQL from that attribute). The procedure (Snowflake Scripting) sets the starting point and truncates Silver and Gold; the mapping then logs one row per reset. Put it first in a 'reset' taskflow followed by the Silver and Gold steps, so the page is rebuilt in its starting state and the BI refresh (post step of the last task) runs too. SQL runners that split files on ';' cut a procedure body: run the CREATE PROCEDURE as one statement.

# Evidence

reset taskflow 6/6 SUCCESS: starting point set, 0 documents in play, Gold rebuilt as all-waiting, BI refreshed[^evidence]

[^evidence]: Field evidence
