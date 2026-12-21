---
type: "IDMC Lesson"
title: "ClickHouse also constant-folds an external-table value into expression names, so an error message logs it: keep secrets out of warehouse SQL entirely"
description: "After moving a hashing salt out of query parameters (which ClickHouse 25.3 writes to query_log, text_log and the server log, L-ENV-078) into an external-table POST body, the salt still leaked: ClickHouse constant-folds…"
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-110"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse also constant-folds an external-table value into expression names, so an error message logs it: keep secrets out of warehouse SQL entirely

After moving a hashing salt out of query parameters (which ClickHouse 25.3 writes to query_log, text_log and the server log, [L-ENV-078](../environment-ops/L-ENV-078.md)) into an external-table POST body, the salt still leaked: ClickHouse constant-folds the value into the expression's name, so any failing query prints it in the exception text and logs. Hash outside the warehouse (in the exporter) or use a key that is not secret; never put a secret into ClickHouse SQL in any form. Also: a quick 'mask' such as `sed 's/=.*/=<MASK>/'` over a one-value-per-line credential file prints the value lines that have no '=', and one lane leaked a password into its transcript that way; never print any line of a credential file ([L-METHOD-087](../claude-method/L-METHOD-087.md)). Refines [L-ENV-078](../environment-ops/L-ENV-078.md).

# Evidence

Found while building a hash-stratified PII-masked sample; one transcript redaction needed (2026-10-04)[^evidence]

[^evidence]: Field evidence
