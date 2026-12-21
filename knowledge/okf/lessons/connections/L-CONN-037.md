---
type: "IDMC Lesson"
title: "Pasting a service-account key into the UI fails on wrapped lines"
description: "Pasting `private_key` into the BigQuery V2 connection form failed with `BaseEncoding DecodingException: Unrecognized character: 0x20` (a space from line wrapping) or a truncated start (missing `-----BEGIN`)."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-037"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-29"}]
stale_after: "2026-10-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Pasting a service-account key into the UI fails on wrapped lines

Pasting `private_key` into the BigQuery V2 connection form failed with `BaseEncoding DecodingException: Unrecognized character: 0x20` (a space from line wrapping) or a truncated start (missing `-----BEGIN`). Use the key-file upload option, or write the exact `private_key` value to a text file and copy it whole.

# Evidence

Connection test 200 after a clean copy (2026-06-29)[^evidence]

[^evidence]: Field evidence
