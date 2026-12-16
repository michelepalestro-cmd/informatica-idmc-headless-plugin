---
type: "IDMC Lesson"
title: "One canonical KB plus a per-agent standing file; one source file per section"
description: "Per-agent knowledge folders with no workflow hook stay empty stubs."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-084"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One canonical KB plus a per-agent standing file; one source file per section

Per-agent knowledge folders with no workflow hook stay empty stubs. One shared canonical knowledge base that every agent reads (nobody forks it), plus a living per-agent STANDING file that each agent's verify step updates on every task, keeps knowledge current; flag organization-wide changes to one owner. For a reference that many agents improve in parallel, keep the source as one file per section (two agents never edit the same file; a binary document silently loses one writer's changes), a deterministic builder that is the only writer of the rendered document, a validator gate, and a contract file; never hand-edit generated outputs. Keeping a shared IDMC knowledge base current and shareable: reference skills built from an earlier snapshot do not contain later lessons, so start each skill with a pointer to read the canonical KB first; when several sessions add lessons the same day, allocate each id at write time from the maximum over the markdown headings and the machine-readable file, write both in one pass and check for duplicate ids (ids moved by five within minutes once); a share gate that reads only text files passes leaks inside .docx, .pptx, .xlsx and PDFs and in file names (a package that passed a text-only gate failed the full gate with about 250 hits), so scan every format and every name, refuse to build the share archive unless the gate is clean, and never weaken the gate to pass ([L-METHOD-090](../claude-method/L-METHOD-090.md)); keep private provenance outside the shared folder, with no link into it.

# Evidence

70 empty stub folders found; two agents editing one binary document had silently lost work; two skills found to be older snapshots (2026-09-30); a share package failed the full gate after passing a text-only one (2026-10-02/03)[^evidence]

[^evidence]: Field evidence
