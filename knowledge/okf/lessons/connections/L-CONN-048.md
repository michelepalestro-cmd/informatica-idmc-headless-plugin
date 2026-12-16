---
type: "IDMC Lesson"
title: "Whether JDBC V2 passes a password to the database is unresolved"
description: "The JDBC V2 plugin XML declares `HASUSERNAME=\"NO\" HASUSERPASSWORD=\"NO\"`."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-048"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-18"}]
stale_after: "2026-12-16"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Whether JDBC V2 passes a password to the database is unresolved

The JDBC V2 plugin XML declares `HASUSERNAME="NO" HASUSERPASSWORD="NO"`. In July 2026, credentials placed in `connParams`, in the URL, in userinfo form or in additional security properties were stripped or ignored: the database's own log showed no password, the driver authenticated as the default account, and the same URL forms worked from a plain `java -cp` test on the host. In August 2026 another setup used the manifest fields `username`/`password` against a database that rejects empty passwords, and tests passed only after a password was set. Diagnose from both ends (the database's auth log) and prefer server-side auth configuration until this is settled.

# Evidence

Both-ends proof of no password (2026-07-26); password-dependent success on another setup (2026-08-16/18)[^evidence]

[^evidence]: Field evidence
