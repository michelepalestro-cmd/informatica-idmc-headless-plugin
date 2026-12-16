---
type: "IDMC Lesson"
title: "Never pass a hashing salt or other secret as a SQL SET or a query parameter: both land in the warehouse's query logs"
description: "When you pseudonymise columns in the warehouse before staging a sample for IDMC (keyed hashes of names, agents or e-mails), the key must not appear in any log."
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-078"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never pass a hashing salt or other secret as a SQL SET or a query parameter: both land in the warehouse's query logs

When you pseudonymise columns in the warehouse before staging a sample for IDMC (keyed hashes of names, agents or e-mails), the key must not appear in any log. ClickHouse records `SET` statements and substitutes HTTP query parameters (`{salt:String}`) into `system.query_log`, `system.text_log` and the server log, so both routes leak the salt. The route that held: send the secret in the HTTP POST body as a one-row external table (multipart `-F '<name>=@<file>;filename=<name>'` plus URL parameters `<name>_structure=s String` and `<name>_format=TabSeparated`) and read it in SQL with `(SELECT any(s) FROM <name>)`. Keep the file root-only (0400) and never put the secret on a command line ([L-METHOD-089](../claude-method/L-METHOD-089.md)); to search for it, use `grep -F -f <file>`. Before the real secret is ever sent, run the same path with a random dummy value, wait for the log flush (about 7.5 s) and grep query_log, text_log and the server log for it; proceed only on 0 hits, and after every real run repeat the grep for the real value and publish nothing if it hits. Check any other engine's query logging the same way before trusting it. Newer evidence: [L-ENV-110](../environment-ops/L-ENV-110.md).

# Evidence

Dummy-value test on ClickHouse 25.3: a value passed as an HTTP query parameter appeared in 2 query_log rows, 1 server.log line and 1 text_log line; the external-table route gave 0 hits and the hash matched a Python reference[^evidence]

[^evidence]: Field evidence
