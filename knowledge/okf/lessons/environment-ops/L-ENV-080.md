---
type: "IDMC Lesson"
title: "Tableau Cloud refuses any non-OAuth BigQuery credential headless"
description: "Publishing a workbook with a BigQuery service-account credential (connectionCredentials with the key in raw, compact, base64 or PEM form, or XML `authentication='auth-service-account'`) fails with 403132 in about 0.2 s,…"
tags: ["environment-ops", "wall"]
x-idmc-id: "L-ENV-080"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau Cloud refuses any non-OAuth BigQuery credential headless

Publishing a workbook with a BigQuery service-account credential (connectionCredentials with the key in raw, compact, base64 or PEM form, or XML `authentication='auth-service-account'`) fails with 403132 in about 0.2 s, identical to a bogus authentication value; `PUT .../connections/<id>` with `authenticationType=auth-service-account` returns 404020 in about 0.1 s, again identical to a bogus type: Tableau rejects the credential before calling Google. Only auth-oauth is accepted headless, and Tableau documents that a service-account BigQuery connection must be created in Tableau Desktop. Headless options: fix the Workspace session-control policy behind expiring OAuth credentials ([L-ENV-064](../environment-ops/L-ENV-064.md)), or stop depending on the live connection with a host-built extract push ([L-ENV-081](../environment-ops/L-ENV-081.md)).

# Evidence

Bogus-twin tests on throwaway workbook copies, all deleted afterwards; a canary republish refused with 403132 while the saved credential was bad[^evidence]

[^evidence]: Field evidence
