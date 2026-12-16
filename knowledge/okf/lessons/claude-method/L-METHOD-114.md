---
type: "IDMC Lesson"
title: "Two consumers of one lock with different freshness thresholds: back-date the lock to release only the looser one"
description: "When a publish lock is honoured by a keeper (blocks if the lock is under 60 min old) and by an extract rebuilder (blocks under 30 min), setting the lock's mtime to 31 minutes ago lets the rebuilder run while the keeper…"
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-114"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two consumers of one lock with different freshness thresholds: back-date the lock to release only the looser one

When a publish lock is honoured by a keeper (blocks if the lock is under 60 min old) and by an extract rebuilder (blocks under 30 min), setting the lock's mtime to 31 minutes ago lets the rebuilder run while the keeper stays blocked. Useful to let a downstream copy follow while the upstream is still being republished. Remove the lock when done.

# Evidence

rebuilder ran at +10 min with a back-dated lock; keeper logged 'fresh lock' until removal[^evidence]

[^evidence]: Field evidence
