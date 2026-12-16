---
type: "IDMC Lesson"
title: "The upload route answers by Content-Type: json 404 MigrationSvc_025, zip 415, multipart 400 MigrationSvc_030"
description: "On `POST /public/core/v3/import/package`: `application/json` gives 404 `MigrationSvc_025 'Import request with identifier [package] doesnt exist'` (the service reads `package` as an import id: a live handler, not a dead…"
tags: ["migration", "overturned", "400", "404"]
x-idmc-id: "L-MIG-009"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The upload route answers by Content-Type: json 404 MigrationSvc_025, zip 415, multipart 400 MigrationSvc_030

On `POST /public/core/v3/import/package`: `application/json` gives 404 `MigrationSvc_025 'Import request with identifier [package] doesnt exist'` (the service reads `package` as an import id: a live handler, not a dead route); `application/zip` and `application/octet-stream` give 415; `multipart/form-data` with an empty or invalid zip gives 400 `MigrationSvc_030 'Invalid import package'` (the validator was reached); multipart with a valid package gives 200. `POST /public/core/v3/import` is 404 'No static resource', and `/import/upload` is `MigrationSvc_025 [upload]`. Vary the Content-Type before calling any upload route absent. Supersedes [L-MIG-063](../migration/L-MIG-063.md).

# Evidence

four encodings on one org (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MIG-063](../migration/L-MIG-063.md)
