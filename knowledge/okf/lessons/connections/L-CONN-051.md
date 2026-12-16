---
type: "IDMC Lesson"
title: "Third-party JDBC drivers load from a file copy plus a restart; the upload-JAR UI is not required"
description: "In July and August 2026, 'Unable to load driver' survived copies of a known-good jar (Java 8 bytecode, a `META-INF/services/java.sql.Driver` entry) into several agent folders plus restarts, and one case was fixed only b…"
tags: ["connections", "overturned"]
x-idmc-id: "L-CONN-051"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Third-party JDBC drivers load from a file copy plus a restart; the upload-JAR UI is not required

In July and August 2026, 'Unable to load driver' survived copies of a known-good jar (Java 8 bytecode, a `META-INF/services/java.sql.Driver` entry) into several agent folders plus restarts, and one case was fixed only by the Administrator upload-JAR flow, so a UI step was budgeted. Later evidence: the driver loaded with no UI upload once the DTM native-library gaps were fixed ([L-AGENT-060](../agent/L-AGENT-060.md)) and the jar sat in the canonical directory (2026-08-19), and on 2026-09-28 a MySQL driver copied into `common/` plus the Simba set for DBMI worked after a restart. The July failures were most likely other gates (native libraries, staging before the engine deployed, no restart). Order: adapter enabled, jar in `common/` (and `deploy_to_main`), restart, test, then a run that lands rows.

# Evidence

Tests SUCCESSFUL and a run wrote 52/52 rows with no UI upload (2026-08-19); 8/8 connections green and lanes ran 12/12 (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-077](../connections/L-CONN-077.md)
