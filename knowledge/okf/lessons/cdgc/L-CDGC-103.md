---
type: "IDMC Lesson"
title: "Scans cost IPUs; configuration, search and content writes are author-time"
description: "Firing a scan is IPU-metered; the July 2026 phrase \"no IPU for metadata operations\" referred to reads and configuration."
tags: ["cdgc", "decision"]
x-idmc-id: "L-CDGC-103"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scans cost IPUs; configuration, search and content writes are author-time

Firing a scan is IPU-metered; the July 2026 phrase "no IPU for metadata operations" referred to reads and configuration. Catalog-source create and update, search, glossary and content writes are author-time work. Budget scans (profiling large warehouses is the expensive part), scope them with filters, and never loop run-until-accepted.

# Evidence

Metering notes across July and September 2026[^evidence]

[^evidence]: Field evidence
