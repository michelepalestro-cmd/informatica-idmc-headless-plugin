---
type: "IDMC Lesson"
title: "Scope a scan with the Metadata Filter Config option group"
description: "In `typeCapabilities` > \"Metadata Extraction\", add one `configurationProperties` group named \"Metadata Filter Config\" per pattern, with `Filter Pivot` = [\"Include Metadata\"], `Filter Type` (e.g."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-027"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scope a scan with the Metadata Filter Config option group

In `typeCapabilities` > "Metadata Extraction", add one `configurationProperties` group named "Metadata Filter Config" per pattern, with `Filter Pivot` = ["Include Metadata"], `Filter Type` (e.g. ["Data Integration"] for an IICS source, or the dataset/schema type for a database or warehouse), `Filter Value` = ["<path pattern>"] and `Filter Conditions` = ["All Types"]. Include-filter warehouse sources to their live datasets so CLAIRE does not answer from stale copies in other datasets. To isolate a failing object, a bisect helper can set one pattern, PUT, scan Metadata Extraction only, print the task statuses and restore the saved original.

# Evidence

Bisect runs on a failing IICS scan; CLAIRE answered from stale copies until the include filter was set[^evidence]

[^evidence]: Field evidence
