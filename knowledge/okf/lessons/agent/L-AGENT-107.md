---
type: "IDMC Lesson"
title: "A Secure Agent auto-upgrade wrote a 1.1 GB package that filled a shared disk and crashed the database next to it"
description: "A Secure Agent that only ran a leftover job in an old org still received an automatic upgrade, which wrote a ~1.1 GB `infa_rpm.tar` under its install directory on a data disk that also held a PostgreSQL data directory."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-107"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Secure Agent auto-upgrade wrote a 1.1 GB package that filled a shared disk and crashed the database next to it

A Secure Agent that only ran a leftover job in an old org still received an automatic upgrade, which wrote a ~1.1 GB `infa_rpm.tar` under its install directory on a data disk that also held a PostgreSQL data directory. The disk filled, PostgreSQL went into a PANIC loop on 'No space left on device', and a CDC job on another agent that read that database failed. Keep an agent's home on its own filesystem or with several GB free, alert on disk usage there, and unregister agents you no longer need: they keep upgrading.

# Evidence

Disk full traced to the upgrade package; database and CDC recovered after space was freed (2026-10-25, 2026-10-26)[^evidence]

[^evidence]: Field evidence
