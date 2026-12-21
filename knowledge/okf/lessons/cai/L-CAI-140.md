---
type: "IDMC Lesson"
title: "Data Access Service Connector XML: a `businessConnector agentOnly=\"true\"`, the JDBC pool attributes and `<dasActions>`"
description: "A designer export shows `<businessConnector agentOnly=\"true\" ...>` with the connection attributes driver, jdbcUrl, username, password (masked), schema, includeTables, excludeTables, checkSqlInjection and the pool settin…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-140"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Access Service Connector XML: a `businessConnector agentOnly="true"`, the JDBC pool attributes and `<dasActions>`

A designer export shows `<businessConnector agentOnly="true" ...>` with the connection attributes driver, jdbcUrl, username, password (masked), schema, includeTables, excludeTables, checkSqlInjection and the pool settings (initialSize, maxActive, minIdle, maxIdle, maxWait, defaultTransactionIsolation, minEvictableIdleTimeMillis, numTestsPerEvictionRun, testOnBorrow, testOnReturn, testWhileIdle, validationQuery). Actions sit in `<dasActions>`, not `<actions>`: `<action name><input><parameter name type="string"/></input><binding><sqlStatement statementId columnCase="lowercase" [maxRows] [maxWaitSeconds]><statement>SQL</statement>[<procedure><parameter id mode="out" name sqlType="string|int|clob|..."/></procedure>]</sqlStatement></binding><output><field name property="<column>"/> | <field xmlElement=""/> (the whole result set) | <field><xquery>...</xquery></field></output></action>`. Inputs are substituted into the SQL text as `'{$name}'` (string substitution, hence the SQL-injection check), every `?` is an OUT parameter of the procedure, INOUT is not supported, and all statements of an action commit once at the end; the runtime schema is data-access.xsd in the engine's data-access jar. The format imports; it could not be run where the publish failed ([L-CAI-139](../cai/L-CAI-139.md)).

# Evidence

a designer export of a probe connector and the engine's data-access.xsd; 4 hand-built variants imported (2026-10-08)[^evidence]

[^evidence]: Field evidence
