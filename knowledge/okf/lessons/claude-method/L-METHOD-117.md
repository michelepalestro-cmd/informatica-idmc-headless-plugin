---
type: "IDMC Lesson"
title: "A secret found in git may already be dead: compare by length and hash before rotating, then remove it with a path-limited commit"
description: "Before rotating a committed key, compare it with the live value without printing either: the length and a short md5 of each, and a history search for the live value (`git log --all -S\"$LIVE\" --oneline | wc -l`)."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-117"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A secret found in git may already be dead: compare by length and hash before rotating, then remove it with a path-limited commit

Before rotating a committed key, compare it with the live value without printing either: the length and a short md5 of each, and a history search for the live value (`git log --all -S"$LIVE" --oneline | wc -l`). If they differ and the verifier accepts only the live value, the committed one is dead: remove the literal (and whatever injects it), ignore the backup copies that still hold it, and record that the live key never entered git. In a shared working tree full of other sessions' changes, commit only your paths (`git commit --only -- <paths>`), and do not push a branch that carries other sessions' unpushed commits without a secret scan of `origin/main..HEAD`.

# Evidence

committed value 52 characters vs live key 64; the verifier accepts only the live key; 0 history hits for the live key, 4 for the dead one (2026-09-30)[^evidence]

[^evidence]: Field evidence
