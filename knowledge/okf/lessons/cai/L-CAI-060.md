---
type: "IDMC Lesson"
title: "Connection attributes written with encrypted=\"false\" are stored and exported in plaintext"
description: "An app connection whose attributes (client id, client secret, password, security token) were authored with `encrypted=\"false\"` stores them in plaintext, and every later v3 export package that includes the connection car…"
tags: ["cai", "security"]
x-idmc-id: "L-CAI-060"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connection attributes written with encrypted="false" are stored and exported in plaintext

An app connection whose attributes (client id, client secret, password, security token) were authored with `encrypted="false"` stores them in plaintext, and every later v3 export package that includes the connection carries them in plaintext. Marking the connector's attribute definitions `masked="true"` did not prevent it; the vendor guide says sensitive fields are not exported, which covers values stored as sensitive, not these. The exact headless form that stores an encrypted value was not established. Treat every export zip as a secret (0600, off shared folders), set secrets after import where possible (designer or the documented `asset/v1/update`), and rotate the credential after any migration.

# Evidence

client id and secret found in plaintext by package inspection (2026-09-28)[^evidence]

[^evidence]: Field evidence
