---
type: "IDMC Lesson"
title: "Exit codes and redirects that hide failures"
description: "Piping a test runner through `tail` makes the pipeline's exit status tail's (0): capture the runner's own exit code."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-036"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Exit codes and redirects that hide failures

Piping a test runner through `tail` makes the pipeline's exit status tail's (0): capture the runner's own exit code. `sudo cmd > /root-owned/log` runs the redirect as the caller, so every cron fire fails with Permission denied (use `sudo sh -c 'cmd > log 2>&1'` and prove the fix with one autonomous fire). `exec > >(tee /var/log/x)` without write permission fails quietly and can mask later failures. A hard-coded shared `/tmp` path created root-owned by one cron breaks later non-root runs: use per-UID temp dirs (`/tmp/<name>.$(id -u)`) with a writability check. Backgrounded Python writes nothing to its log until exit unless run with `python -u`. Use `grep -F` for literal dotted keys. Newer evidence: [L-ENV-115](../environment-ops/L-ENV-115.md).

# Evidence

A gate reported rc=0 over 53 collection errors; a watchdog cron failed silently until the redirect moved inside sudo[^evidence]

[^evidence]: Field evidence
