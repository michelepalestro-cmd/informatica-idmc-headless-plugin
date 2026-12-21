---
type: "IDMC Lesson"
title: "Vendor host prerequisites for a Secure Agent (documented)"
description: "Documented, not re-measured: Windows needs 4 CPU, 16 GB RAM, at least 5 GB free on a 250 GB disk, the MSVC++ 2015 runtime and outbound 443; Linux needs at least 11 GB free, a `libidn.so.11` (symlink it on newer distros)…"
tags: ["agent", "law"]
x-idmc-id: "L-AGENT-005"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-15"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-15"}]
stale_after: "2026-12-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Vendor host prerequisites for a Secure Agent (documented)

Documented, not re-measured: Windows needs 4 CPU, 16 GB RAM, at least 5 GB free on a 250 GB disk, the MSVC++ 2015 runtime and outbound 443; Linux needs at least 11 GB free, a `libidn.so.11` (symlink it on newer distros) and a non-root install user. Engines are enabled per runtime environment and connectors per add-on connector list; see [L-AGENT-039](../agent/L-AGENT-039.md) for the headless route.

# Evidence

Vendor Getting Started guide citations (2026-08-15)[^evidence]

[^evidence]: Field evidence
