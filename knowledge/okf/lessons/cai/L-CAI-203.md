---
type: "IDMC Lesson"
title: "Data Access Service (DAS) system service: execSQL / execMultiSQL request and response shape, agent only"
description: "The process engine's DAS runs arbitrary SQL, DDL, stored procedures and batched DML against a JDBC data source configured on the Secure Agent, invoked as service `execSQL` (input `dataAccessRequest`) or `execMultiSQL` (…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-203"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Access Service (DAS) system service: execSQL / execMultiSQL request and response shape, agent only

The process engine's DAS runs arbitrary SQL, DDL, stored procedures and batched DML against a JDBC data source configured on the Secure Agent, invoked as service `execSQL` (input `dataAccessRequest`) or `execMultiSQL` (input `multiDataAccessRequest`). Request `tDataAccessRequest`: `<sqlStatement>` with `statementId`, `hasResultSet`, `columnCase` (lowercase, uppercase, unchanged), `maxRows` and `maxWaitSeconds` (0 = unlimited), `includeMetadata`, `<statement>` with `?` markers and ordered `<parameter><sqlType>string|byte|short|int|long|float|double|date|binary|clob</sqlType><data>..</data></parameter>`, plus `<dataSource>`. Response fields: statementId, sqlcode, sqlstate, errorMessage, metadata, row[], updatedRows. It only runs on an agent, so cloud processes and guides call a thin proxy process published with Run On = the agent group; it is distinct from the Data Access Service Connector of [L-CAI-140](../cai/L-CAI-140.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
