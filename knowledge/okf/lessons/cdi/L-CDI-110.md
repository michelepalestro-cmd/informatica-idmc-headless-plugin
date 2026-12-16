---
type: "IDMC Lesson"
title: "Taskflow shape, an explicit error policy, and one parameterized definition"
description: "- **Shape:** a master flow runs INGEST → QUALITY → CURATED, with CURATED sequential (dimensions before facts) and parallelism only inside a stage."
tags: ["cdi", "decision"]
x-idmc-id: "L-CDI-110"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Taskflow shape, an explicit error policy, and one parameterized definition

- **Shape:** a master flow runs INGEST → QUALITY → CURATED, with CURATED sequential (dimensions before facts) and parallelism only inside a stage. - **Error policy, stated up front:** ingest failure aborts all; a quality breach aborts; a curated failure aborts; per-row rejects within threshold route and continue. - **Parameterization:** use one definition plus a parameter set (the scheduler passes `$$LOAD_DATE`), not clones per date or environment. No endpoint, file format or upload mechanism for CDI parameter sets was captured.

# Evidence

Documented, not live-proven: a third-party reference implementation; not live-probed; no parameter-set endpoint captured[^evidence]

[^evidence]: Field evidence
