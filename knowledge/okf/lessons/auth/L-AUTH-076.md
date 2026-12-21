---
type: "IDMC Lesson"
title: "API coverage is uneven: write is weakest, catalog and MDM are richest"
description: "The public API surface is incomplete and write coverage is its weakest part: catalog and MDM expose richer APIs than integration, while Data Integration exposes mainly operational APIs (schedule, monitor, logs, status)."
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-076"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-14"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# API coverage is uneven: write is weakest, catalog and MDM are richest

The public API surface is incomplete and write coverage is its weakest part: catalog and MDM expose richer APIs than integration, while Data Integration exposes mainly operational APIs (schedule, monitor, logs, status). Routes fall into three tiers (documented public, undocumented but used by the UI, gated), and REST coverage is wider than MCP. Mapping design over API or MCP is not a documented public capability; the design gap is worked around by cloning tasks and by package import (see the CDI headless routes).

# Evidence

consistent with this KB's API route corpus and probes (see 12 - Reference Library)[^evidence]

[^evidence]: Field evidence
