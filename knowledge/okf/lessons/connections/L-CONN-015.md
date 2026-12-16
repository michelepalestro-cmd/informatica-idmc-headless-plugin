---
type: "IDMC Lesson"
title: "A passing test is not the proof; a run that lands rows is"
description: "A connection test only proves the handshake."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-015"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-19"}]
stale_after: "2026-12-17"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A passing test is not the proof; a run that lands rows is

A connection test only proves the handshake. It can pass with a wrong password (JDBC V2), and it can fail while the path works for jobs. The definitive proof of a connection is a mapping run that lands rows in the target, checked by count.

# Evidence

Test and run results diverged on JDBC V2 connections (2026-08-18/19)[^evidence]

[^evidence]: Field evidence
