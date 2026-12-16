---
type: "IDMC Lesson"
title: "The BigQuery private-key format differs by engine and pod: test each consumer, split connections"
description: "Never send real newlines in `privateKey` (the v2 API strips them and the key fails as 'Invalid PKCS#8 data')."
tags: ["connections", "overturned"]
x-idmc-id: "L-CONN-035"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The BigQuery private-key format differs by engine and pod: test each consumer, split connections

Never send real newlines in `privateKey` (the v2 API strips them and the key fails as 'Invalid PKCS#8 data'). Beyond that, the accepted form varies: on one dmp-us pod CDI accepted the stripped base64 body, but the Data Gateway behind CLAIRE GPT data queries required the full PEM with literal `\n` escapes exactly as in the service-account JSON; on another dm-us pod the CDI BigQuery V2 connector accepted only the PEM body without the BEGIN/END header lines and rejected the escaped-PEM form, while Database Ingestion's Simba JDBC driver rejected the header-less form and accepted the PEM form (the reports call it 'escaped PEM'; the script's replace was a byte-for-byte no-op, so probably the unmodified PEM). Test each candidate per engine (CDI test, DBMI deploy, a gateway query) and keep one BigQuery connection per consumer when they disagree.

# Evidence

'Invalid PKCS#8 data' on the wrong form per engine; 5 formats tested against CDI and DBMI (2026-09-22 to 2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-082](../connections/L-CONN-082.md)
* [L-CONN-083](../connections/L-CONN-083.md)
