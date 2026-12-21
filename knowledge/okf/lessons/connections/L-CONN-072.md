---
type: "IDMC Lesson"
title: "A preview connector build can crash pmdtm before any write"
description: "With a preview (SNAPSHOT) FabricDW connector build, every Fabric mapping task aborted during session prepare: pmdtm exit 134 (SIGABRT) at `trepcnx.cpp:296` (`TRepConnection::setAttributes`), even for a probe task with c…"
tags: ["connections", "error"]
x-idmc-id: "L-CONN-072"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-07"}]
stale_after: "2026-11-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A preview connector build can crash pmdtm before any write

With a preview (SNAPSHOT) FabricDW connector build, every Fabric mapping task aborted during session prepare: pmdtm exit 134 (SIGABRT) at `trepcnx.cpp:296` (`TRepConnection::setAttributes`), even for a probe task with correct runtime binding. It was not a library, ODBC, datatype or capacity problem, and a bigger capacity would not help because the crash comes before any write. Check the connector package version on the agent; a preview build needs a vendor fix or a GA build.

# Evidence

Crash reproduced on a correctly bound probe task (2026-07-07)[^evidence]

[^evidence]: Field evidence
