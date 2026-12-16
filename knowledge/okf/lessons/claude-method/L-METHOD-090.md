---
type: "IDMC Lesson"
title: "Sanitize with identifier and prose rules, prove the gate both ways, then read the output"
description: "Word-boundary regexes miss names embedded in identifiers (`<name>_iam`, `wh_<name>`): use substring rules for identifiers and two replacements per name (an identifier form and a prose form)."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-090"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sanitize with identifier and prose rules, prove the gate both ways, then read the output

Word-boundary regexes miss names embedded in identifiers (`<name>_iam`, `wh_<name>`): use substring rules for identifiers and two replacements per name (an identifier form and a prose form). Prove the gate fails on the private build and passes on the clean one. A leak gate proves nothing leaked, not that the result still works: blanket replacements produced unrunnable commands in code fences, collapsed distinct table rows into identical targets and left dangling tool references, so handle each context separately and read the generated output. Filter non-domain content (workspace rules, deck branding, personal task boards) out of a portable skill rather than paraphrasing it.

# Evidence

The gate failed the private skill on 233 leaks and passed the public one; three defects were found only by reading the output[^evidence]

[^evidence]: Field evidence
