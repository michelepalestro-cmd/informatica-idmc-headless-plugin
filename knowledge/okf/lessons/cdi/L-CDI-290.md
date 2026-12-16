---
type: "IDMC Lesson"
title: "Read the real DTM buffers and the generated JDBC V2 SQL from the session log: TM_6660 for pool and block size, DBG_21699 for back-pressure, JDBC_V2_10000 for the exact SELECT and INSERT"
description: "The session log of a JDBC V2 mapping task states what actually ran: `TM_6660 Total Buffer Pool size is <n> bytes and Block size is <m> bytes` (left at defaults, one task with wide ports got a 22 MB pool and 1.2 MB block…"
tags: ["cdi", "fact", "512", "DBG_21699", "TM_6187", "TM_6660", "TM_6966"]
x-idmc-id: "L-CDI-290"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read the real DTM buffers and the generated JDBC V2 SQL from the session log: TM_6660 for pool and block size, DBG_21699 for back-pressure, JDBC_V2_10000 for the exact SELECT and INSERT

The session log of a JDBC V2 mapping task states what actually ran: `TM_6660 Total Buffer Pool size is <n> bytes and Block size is <m> bytes` (left at defaults, one task with wide ports got a 22 MB pool and 1.2 MB blocks; with session properties set, 512 MB / 32 MB and 1 GB / 32 MB), `TM_6966 Reducing estimate of the amount of buffer pool memory required` when the request is trimmed, `TM_6187 Session target-based commit interval is [10000]`, and `JDBC_V2_10000 [INFO]` lines with the connection string and the exact SELECT and INSERT the reader and writer issued. `DBG_21699 Waiting for consumer to free buffer block. Please increase the dtm buffer pool size.` from the READER thread means the downstream is slower than the read; on a long read that back-pressure is what precedes the 'Premature EOF' of [L-CDI-267](../cdi/L-CDI-267.md). Use block size / declared row width to predict rows per INSERT ([L-CDI-262](../cdi/L-CDI-262.md)) before changing batch sizes. The start-of-session warnings 'Invalid value false for attribute Truncate Target / Apply Custom Schema' are harmless defaults.

# Evidence

Three session logs of JDBC V2 tasks (defaults and two tuned configurations) read side by side (2026-11-01)[^evidence]

[^evidence]: Field evidence
