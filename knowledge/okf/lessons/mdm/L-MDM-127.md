---
type: "IDMC Lesson"
title: "Merge invariants to check daily: no merged loser left in the golden table, every loser has an active alias, no anchor id held by two golden rows"
description: "After merges start, check every day: (1) no merged-away id is still present as a golden row; (2) every merged-away id has an active alias that redirects to its survivor, so old references keep resolving; (3) no authorit…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-127"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Merge invariants to check daily: no merged loser left in the golden table, every loser has an active alias, no anchor id held by two golden rows

After merges start, check every day: (1) no merged-away id is still present as a golden row; (2) every merged-away id has an active alias that redirects to its survivor, so old references keep resolving; (3) no authoritative anchor id is held by two golden rows; (4) no entity id has two live versions; and (5) the list of known false merges awaiting un-merge counts down to 0. Run each merge class the same way: write candidates (run id, survivor, loser, reason, status), dry run, apply in chunks that release the shared writer lock between chunks, and keep an undo table. The acceptance gates for a fresh build (uniqueness, coverage) do not catch a loser that comes back or an alias that was never written.

# Evidence

a production mastering build, 2026-10: a daily duplicate guard after several hundred class-based merges[^evidence]

[^evidence]: Field evidence
