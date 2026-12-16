---
type: "IDMC Lesson"
title: "CLAIRE lags fresh scans, goes blind while a source scans, and trips on duplicate sources"
description: "CLAIRE GPT answers from the catalog index."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-090"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE lags fresh scans, goes blind while a source scans, and trips on duplicate sources

CLAIRE GPT answers from the catalog index. Newly created or rescanned sources were unanswerable for hours; about 30 minutes after a migration, glossary and PII questions passed while lineage and NL-to-SQL still failed (probably index lag). While a source's scan is RUNNING, CLAIRE returns "no relevant information" for its assets, so do not rescan within about 40 minutes of a demo. Legacy duplicate sources with the same table names and stale copies in other datasets make CLAIRE pick the wrong asset: purge them and include-filter the live sources, then retest before switching a demo to a new org.

# Evidence

Parity test after a migration (2026-09-29); answerability times (2026-09-24); blind during a scan (2026-09-26)[^evidence]

[^evidence]: Field evidence
