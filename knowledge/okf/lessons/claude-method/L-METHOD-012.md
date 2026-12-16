---
type: "IDMC Lesson"
title: "Keep a GET-only probe harness and a dry-run ops script instead of one-off probes"
description: "Wrap preflight and probing in a script you keep: it logs in on every plane, is GET-only by default, gates writes behind an explicit flag (for example `--allow-write` for a create-and-delete round trip), offers `--dry-ru…"
tags: ["claude-method", "recipe"]
x-idmc-id: "L-METHOD-012"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep a GET-only probe harness and a dry-run ops script instead of one-off probes

Wrap preflight and probing in a script you keep: it logs in on every plane, is GET-only by default, gates writes behind an explicit flag (for example `--allow-write` for a create-and-delete round trip), offers `--dry-run` that prints a body without sending it, and encodes the traps once (bogus-twin fake-200 filter, empty-POST verb probe, per-agent health read instead of the runtime-environment list, the verified connection body). Re-run it and stamp `last_verified` before relying on a live row. Fresh one-off probes re-learn every trap.

# Evidence

The July endpoint corpus was built with such a harness; walked-back conclusions came from ad-hoc probes[^evidence]

[^evidence]: Field evidence
