---
type: "IDMC Lesson"
title: "Plan one JDBC connection per database when you provision: adding them later needs the stored password, which REST never returns, so 940 tables waited on a human"
description: "A JDBC V2 profile only sees its connection's schema (L-DQ-134), so profiling 27 more databases needed 27 more connections."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-136"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-05"}]
stale_after: "2027-03-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Plan one JDBC connection per database when you provision: adding them later needs the stored password, which REST never returns, so 940 tables waited on a human

A JDBC V2 profile only sees its connection's schema ([L-DQ-134](../dq-profiling/L-DQ-134.md)), so profiling 27 more databases needed 27 more connections. Creating them headless needs the reader's password, because GET returns '***' ([L-CONN-007](../connections/L-CONN-007.md)). The session's search for that password in local files and the cloud secret store was rightly denied by the permission classifier as credential exploration, and it stopped there rather than working around it ([L-METHOD-121](../claude-method/L-METHOD-121.md)). Two paths remained for the owner: copy the connection in Administrator and change only the Schema (the copy keeps the password), or provide the secret through an approved store. Create the per-database connections, or a vault-backed secret, when the agent and reader user are first set up. Refines [L-DQ-134](../dq-profiling/L-DQ-134.md).

# Evidence

920 legacy tables in 27 databases plus 4 tables in a second schema blocked; one permission denial ('Credential Exploration'); 2026-11-05[^evidence]

[^evidence]: Field evidence
