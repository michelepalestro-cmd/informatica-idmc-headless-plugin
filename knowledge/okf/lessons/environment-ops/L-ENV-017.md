---
type: "IDMC Lesson"
title: "MSYS path conversion rewrites leading-slash arguments"
description: "git-bash converts arguments that look like POSIX paths into Windows paths: `/api/v2/connection` passed to a helper script, or `/subscriptions/...` passed to `--ids`, arrives mangled."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-017"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MSYS path conversion rewrites leading-slash arguments

git-bash converts arguments that look like POSIX paths into Windows paths: `/api/v2/connection` passed to a helper script, or `/subscriptions/...` passed to `--ids`, arrives mangled. Export `MSYS_NO_PATHCONV=1` only for the IDMC REST helpers that take path arguments; never set it globally, because it breaks the az launcher and the gcloud/bq wrapper scripts. For az, use the `-g` / `-n` forms instead of `--ids`.

# Evidence

Mangled REST paths fixed after the export; the az launcher broke with the variable set globally[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-ENV-053](../environment-ops/L-ENV-053.md)
