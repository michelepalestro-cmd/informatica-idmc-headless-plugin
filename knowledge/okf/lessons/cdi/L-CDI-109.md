---
type: "IDMC Lesson"
title: "Layering: RAW append-only, CURATED, ERROR, stamped in the ingest mapping"
description: "RAW is append-only (an immutable audit of every ingest, which lets you reprocess without re-fetching the source), CURATED is modelled and mutable, and ERROR holds rejects."
tags: ["cdi", "decision"]
x-idmc-id: "L-CDI-109"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Layering: RAW append-only, CURATED, ERROR, stamped in the ingest mapping

RAW is append-only (an immutable audit of every ingest, which lets you reprocess without re-fetching the source), CURATED is modelled and mutable, and ERROR holds rejects. Stamp every RAW row with the run id, source file name and load timestamp inside the ingest mapping itself, not afterwards.

# Evidence

Documented, not live-proven: a third-party reference implementation; not live-probed[^evidence]

[^evidence]: Field evidence
