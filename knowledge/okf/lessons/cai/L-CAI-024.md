---
type: "IDMC Lesson"
title: "Test XQuery offline, and write regex-bearing XQuery with a file tool, never a heredoc"
description: "Process logic is XQuery/XPath 3.0 inside `<expression language=\"XQuery\">`; functions seen working include `normalize-space`, `concat`, `string-join`, `tokenize`, `matches`, `replace`, `castable as xs:decimal` and `util:…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-024"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Test XQuery offline, and write regex-bearing XQuery with a file tool, never a heredoc

Process logic is XQuery/XPath 3.0 inside `<expression language="XQuery">`; functions seen working include `normalize-space`, `concat`, `string-join`, `tokenize`, `matches`, `replace`, `castable as xs:decimal` and `util:generateUUID()`. Test expressions offline first (for example with the Python elementpath library) against a case table. Shell heredocs and inline scripts altered backslashes (`\b` became a 0x08 byte, `\p` and `\s` vanished), so write such code with a file-editing tool and scan for control bytes (`grep -P '\x08'`) before deploying.

# Evidence

a 0x08 byte caught before a deploy (2026-09-28)[^evidence]

[^evidence]: Field evidence
