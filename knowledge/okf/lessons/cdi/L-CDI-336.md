---
type: "IDMC Lesson"
title: "A killed mapgen deploy leaves its live lock: later deploys wait up to 45 minutes"
description: "mapgen allows one live import or run at a time per machine through `~/.idmc_mapgen/live.lock` (`MAPGEN_STATE_DIR`)."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-336"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A killed mapgen deploy leaves its live lock: later deploys wait up to 45 minutes

mapgen allows one live import or run at a time per machine through `~/.idmc_mapgen/live.lock` (`MAPGEN_STATE_DIR`). The lock is removed in a `finally`, so a deploy that is killed (for example by a 10-minute command timeout while it polls an import) leaves the file. Every later deploy then prints the org guard and sits silently in `live_lock` until the file is older than 45 minutes, which looks exactly like a hung IDMC import. Check before blaming IDMC: `cat ~/.idmc_mapgen/live.lock` gives the owner pid; if that process is gone, delete the file. A small v3 export that completes in seconds shows the migration service is healthy. Start long deploys in the background so a timeout cannot kill them mid-wait, and run only one session's deploys against an org at a time.

# Evidence

Two deploys stuck after ORG GUARD OK; faulthandler dump showed lock.py live_lock; a probe export SUCCESSFUL in seconds (one org)[^evidence]

[^evidence]: Field evidence
