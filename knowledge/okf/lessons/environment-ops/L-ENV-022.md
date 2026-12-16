---
type: "IDMC Lesson"
title: "Windows Cloud SDK traps: spaces in the SDK path, pscp, console encoding"
description: "Stock `gcloud` and `bq` launchers break when the Cloud SDK path contains a space: wrap them to call the SDK's bundled Python directly (`<sdk>/platform/bundledpython/python.exe <sdk>/bin/bootstrapping/bq.py`, `<sdk>/lib/…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-022"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Windows Cloud SDK traps: spaces in the SDK path, pscp, console encoding

Stock `gcloud` and `bq` launchers break when the Cloud SDK path contains a space: wrap them to call the SDK's bundled Python directly (`<sdk>/platform/bundledpython/python.exe <sdk>/bin/bootstrapping/bq.py`, `<sdk>/lib/gcloud.py`) with `CLOUDSDK_ROOT_DIR` exported. `gcloud compute scp --recurse` (pscp) can fail on local paths with spaces: copy files one by one. The Windows console's cp1252 encoding breaks Python writers on emoji and other non-ASCII text: set `PYTHONIOENCODING=utf-8` (and `PYTHONUTF8=1`), and pass payloads through files rather than heredocs, where apostrophes also break. Minimal VM images can lack `python3-venv`.

# Evidence

The wrappers worked; per-file copy succeeded; writer failures reproduced and fixed[^evidence]

[^evidence]: Field evidence
