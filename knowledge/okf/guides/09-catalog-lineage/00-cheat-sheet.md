---
type: "IDMC Cheat Sheet"
title: "Catalog, glossary, classification and lineage (CDGC): cheat sheet"
description: "Register and scan sources into Cloud Data Governance and Catalog, load a glossary, link terms and classifications to assets, and produce or read lineage: use this whenever a user asks to catalog, govern, search or trace data in IDMC."
tags: ["cdgc", "cheat-sheet"]
x-idmc-id: "G:09-catalog-lineage/00-cheat-sheet"
x-idmc-source: "knowledge/09-catalog-lineage/README.md"
generated: {"by": "idmc-mp/kb"}
sources: [{"id": "source", "resource": "knowledge/09-catalog-lineage/README.md", "title": "Source document (edit this, then rebuild)"}]
---

# Catalog, glossary, classification and lineage (CDGC): cheat sheet

Register and scan sources into Cloud Data Governance and Catalog, load a glossary, link terms and classifications to
assets, and produce or read lineage: use this whenever a user asks to catalog, govern, search or trace data in IDMC.

**Start with:** `/informatica-idmc-headless:catalog <source or connection>`; check auth with `toolkit/lib/idmc_cdgc.py jwt-check` (it also
has `sources`, `source-get`, `source-create`, `source-update`, `scan`, `job`, `search`, `glossary-create`, `link`); open
[01 CDGC APIs & Auth](../../../09-catalog-lineage/01-cdgc-apis-auth.md) first.

**The law:** three headers on every call (`Authorization: Bearer <cdlg_app JWT>`, `IDS-SESSION-ID`, `X-INFA-ORG-ID`);
`data360/*` on `idmc-api.<domain>`, `ccgf-*` on `cdgc-api.<domain>`; a 404 on the pod host is a wrong host, not a wall
(L-CDGC-001, L-CDGC-002, L-CDGC-005). Every route here is probe-derived: re-probe when the build changes (L-CDGC-010).

## What works (headless)

| Task | How (exact route/tool/command) | Lesson |
|---|---|---|
| Mint the JWT | `POST /identity-service/api/v1/jwt/Token?client_id=cdlg_app&nonce=<n>` with `IDS-SESSION-ID`; lives 30 min, cache ~20, re-mint on 401 | L-CDGC-001 |
| List types and their options | `GET .../ccgf-catalog-source-management/api/v1/datasourceTypes`; `.../type/<Type>/capability/<Cap>/configuration` (404 = not offered) | L-CDGC-016, L-CDGC-234 |
| Create a catalog source | multipart `POST .../datasources` (no trailing slash), one part `dataSource`, body cloned from a same-type source, every id remapped | L-CDGC-014, L-CDGC-015 |
| Update or rename a source | GET, back up, edit, multipart `PUT .../datasources/<id>` with `id` kept in the JSON | L-CDGC-020, L-CDGC-163 |
| Run a scan | `POST idmc-api .../data360/executable/v1/catalogsource/<id>` `{"capabilityNames":[display names]}` | L-CDGC-034, L-CDGC-035 |
| Poll a scan | `GET .../data360/observable/v1/jobs/<jobId>?expandChildren=TASK-HIERARCHY` every 20-40 s | L-CDGC-037 |
| Cancel a stuck job | `POST cdgc-api .../ccgf-orchestration-management-api-server/api/v1/jobs/<jobId>/operations/cancel`; poll for CANCELLED | L-CDGC-225 |
| Search | `POST .../data360/search/api/v1/search` + `X-INFA-SEARCH-LANGUAGE: elasticsearch` (`term`, `bool`, `wildcard`, `exists`), sorted on `core.identity` | L-CDGC-073, L-CDGC-165, L-CDGC-169 |
| Glossary domain / term | `POST .../data360/content/v1/assets` with `core.classType` Domain or BusinessTerm (term names its `parent`) | L-CDGC-050, L-CDGC-051 |
| Rename / describe | `PATCH .../content/v1/assets/<id>` segment `summary` (technical assets: `core.description` only) | L-CDGC-053, L-CDGC-164 |
| Link terms to assets | PATCH segment `glossary`, or batch many in one `ccgf-contentv2/api/v1/publish` | L-CDGC-056, L-CDGC-174 |
| Apply a classification | PATCH segment `dataClassification` with an existing `core.DataElementClassification` | L-CDGC-060 |
| CDI lineage | IICS source with Metadata Extraction + Lineage Discovery, then `connectionAssignment?operationType=MERGE` per unresolved reference | L-CDGC-029, L-CDGC-159 |
| Read lineage | `GET .../search/v1/assets/<identity>?scheme=internal&segments=all` (`lineage` segment, hop by hop) | L-CDGC-181 |
| Curated lineage edges | contentv2 publish RELATIONSHIP `core.DataSetDataFlow` (tables) / `core.DirectionalDataFlow` (columns) | L-CDGC-179 |
| Catalog DQ score | runtime env in the Scope groups, RuleInstance publish + sync, `capabilityNames: ["Data Quality"]` | L-CDGC-143, L-CDGC-161, L-CDGC-166 |

## What doesn't work, and the workaround

| Wall | Workaround | Lesson |
|---|---|---|
| REST `DELETE` purges metadata but leaves the definition | delete the definition in MCC > Catalog Sources; keep an id list | L-CDGC-047 |
| Bulk-accept of CLAIRE classifications | auto-accept threshold on the source + rescan; manual PATCH for a reviewed list | L-CDGC-061, L-CDGC-060 |
| Steward / owner assignment | MCC > Associations > Stakeholders; keep ownership as code | L-CDGC-066 |
| DAM policy authoring | build the first policy in the UI; demo controls as warehouse views | L-CDGC-067 |
| Marketplace delivery template | headed-browser automation of the Marketplace app | L-CDGC-096 |
| CDGC content in a v3 package (`MigrationSvc_034`) | rebuild in the target through the APIs from a read-only export | L-CDGC-071, L-CDGC-104 |
| `/data360/lineage/*` graph routes not served | walk the `lineage` segment asset by asset | L-CDGC-181 |
| Generic JDBC type has no Lineage Discovery | IICS source + MERGE, curated edges for in-database logic | L-CDGC-234 |
| Catalog profiling of BigQuery fails with no message | profile BigQuery with Data Profiling profiles | L-CDGC-184 |

## Fastest safe path

1. Prove the org, mint the JWT, `jwt-check`. Read-back: a search returns hits (or a real empty JSON, not a 0-byte 200:
   a new tenant needs one interactive open of DGC first) (L-CDGC-006, L-CDGC-213).
2. List existing sources; reuse one that covers the system. Read-back: `GET .../datasources` plus your own name-to-id
   map, since the list can come back empty (L-CDGC-017, L-CDGC-018).
3. Clone a same-type source, remap connection, runtime (also in every Scope group) and ids, DQ automation switches off.
   Read-back: GET shows no old ids (L-CDGC-015, L-CDGC-217, L-CDGC-152).
4. Select the agent's Metadata services, run Metadata Extraction alone first, one source at a time (ask first: scans
   are IPU-metered). Read-back: every task COMPLETED (L-CDGC-045, L-CDGC-103).
5. Confirm the harvest in search: tables AND views, fresh `lastScanned`. Read-back: counts per class (L-CDGC-039,
   L-CDGC-139).
6. Add profiling, classification or DQ only once the asset list holds the intended tables. Read-back: `core.profiled`
   counts (L-CDGC-152, L-CDGC-077).
7. Glossary: search before create, keep a registry and undo file. Read-back: terms Published by search (L-CDGC-052,
   L-CDGC-175).
8. Link terms in one batched publish. Read-back: the asset's `glossary` segment (L-CDGC-174).
9. Lineage: scan the database source, then the IICS source; MERGE references one job at a time. Read-back: walk
   upstream from the end asset to the system of record (L-CDGC-187, L-CDGC-210, L-CDGC-232).

## Top traps

- 500 "Login sessionID is missing" or 401 on data360 -> headers missing -> send all three (L-CDGC-002, L-CDGC-003).
- 415 on create -> JSON body -> multipart part `dataSource`; 500 "Custom flag cannot be null" -> set `custom`,
  `endOfLife` (L-CDGC-014).
- 400 "dataSource id in request path and body do not match" -> `id` stripped -> keep it; diff capabilities by name
  (L-CDGC-163, L-CDGC-212).
- 500 "no capability is being chosen" -> empty `capabilityNames` -> list them; 406 "Job is in progress" -> a job holds
  the lock -> cancel it, never loop (L-CDGC-034, L-CDGC-225).
- Rule Profiling FAILED in 0-1 s, no text -> no runtime env in the Scope groups -> add both groups (L-CDGC-143,
  L-CDGC-216).
- "None of the Assets met filter criteria" on PostgreSQL -> filter `db.schema.*` -> use `schema.*`; Filter Type Tables
  skips views -> add a Views group (L-CDGC-026, L-CDGC-177).
- Stale or duplicate assets after a rescan -> Metadata Change Option Retain -> set Delete (but Retain when narrowing a
  filter, or Delete purges the dropped scope) (L-CDGC-028, L-CDGC-223).
- Search 500 -> unknown field name, not an outage; `match` -> 400; unsorted paging drops assets (L-CDGC-076, L-CDGC-165,
  L-CDGC-169).
- A Published term DELETE reports success and stays -> verify every delete by search (L-CDGC-059).
- A scan blanks curated descriptions -> also set them in the source system, re-run curation (L-CDGC-055).
- MERGE job "completes" for a nonexistent reference; overlapping MERGE/SPLIT both FAIL -> one at a time, prove by a
  lineage read (L-CDGC-159, L-CDGC-210).
- Lineage shows old mapping logic -> the task has not run since the change -> run the task once (L-CDGC-197).

## Go deeper

- [01 CDGC APIs & Auth](../../../09-catalog-lineage/01-cdgc-apis-auth.md): hosts, the three headers, status triage, entitlement checks.
- [02 Catalog sources](../../../09-catalog-lineage/02-catalog-sources-create-scan-update-purge.md): create, clone, scan, poll, cancel, rename, purge.
- [03 Glossary, links & classification](../../../09-catalog-lineage/03-glossary-links-classification.md): domains, terms, links, dictionary, classifications.
- [04 Search, lineage & marketplace](../../../09-catalog-lineage/04-search-lineage-marketplace.md): ES search, coverage, lineage stitching, Marketplace.
- [05 CDGC gaps & gotchas](../../../09-catalog-lineage/05-cdgc-gaps-gotchas.md): the headless matrix and the walls still standing.
- [lessons.md](../../../09-catalog-lineage/lessons.md): every CDGC lesson with evidence; grep it before any call.

# Lessons cited

* [L-CDGC-001](../../lessons/cdgc/L-CDGC-001.md)
* [L-CDGC-002](../../lessons/cdgc/L-CDGC-002.md)
* [L-CDGC-003](../../lessons/cdgc/L-CDGC-003.md)
* [L-CDGC-005](../../lessons/cdgc/L-CDGC-005.md)
* [L-CDGC-006](../../lessons/cdgc/L-CDGC-006.md)
* [L-CDGC-010](../../lessons/cdgc/L-CDGC-010.md)
* [L-CDGC-014](../../lessons/cdgc/L-CDGC-014.md)
* [L-CDGC-015](../../lessons/cdgc/L-CDGC-015.md)
* [L-CDGC-016](../../lessons/cdgc/L-CDGC-016.md)
* [L-CDGC-017](../../lessons/cdgc/L-CDGC-017.md)
* [L-CDGC-018](../../lessons/cdgc/L-CDGC-018.md)
* [L-CDGC-020](../../lessons/cdgc/L-CDGC-020.md)
* [L-CDGC-026](../../lessons/cdgc/L-CDGC-026.md)
* [L-CDGC-028](../../lessons/cdgc/L-CDGC-028.md)
* [L-CDGC-029](../../lessons/cdgc/L-CDGC-029.md)
* [L-CDGC-034](../../lessons/cdgc/L-CDGC-034.md)
* [L-CDGC-035](../../lessons/cdgc/L-CDGC-035.md)
* [L-CDGC-037](../../lessons/cdgc/L-CDGC-037.md)
* [L-CDGC-039](../../lessons/cdgc/L-CDGC-039.md)
* [L-CDGC-045](../../lessons/cdgc/L-CDGC-045.md)
* [L-CDGC-047](../../lessons/cdgc/L-CDGC-047.md)
* [L-CDGC-050](../../lessons/cdgc/L-CDGC-050.md)
* [L-CDGC-051](../../lessons/cdgc/L-CDGC-051.md)
* [L-CDGC-052](../../lessons/cdgc/L-CDGC-052.md)
* [L-CDGC-053](../../lessons/cdgc/L-CDGC-053.md)
* [L-CDGC-055](../../lessons/cdgc/L-CDGC-055.md)
* [L-CDGC-056](../../lessons/cdgc/L-CDGC-056.md)
* [L-CDGC-059](../../lessons/cdgc/L-CDGC-059.md)
* [L-CDGC-060](../../lessons/cdgc/L-CDGC-060.md)
* [L-CDGC-061](../../lessons/cdgc/L-CDGC-061.md)
* [L-CDGC-066](../../lessons/cdgc/L-CDGC-066.md)
* [L-CDGC-067](../../lessons/cdgc/L-CDGC-067.md)
* [L-CDGC-071](../../lessons/cdgc/L-CDGC-071.md)
* [L-CDGC-073](../../lessons/cdgc/L-CDGC-073.md)
* [L-CDGC-076](../../lessons/cdgc/L-CDGC-076.md)
* [L-CDGC-077](../../lessons/cdgc/L-CDGC-077.md)
* [L-CDGC-096](../../lessons/cdgc/L-CDGC-096.md)
* [L-CDGC-103](../../lessons/cdgc/L-CDGC-103.md)
* [L-CDGC-104](../../lessons/cdgc/L-CDGC-104.md)
* [L-CDGC-139](../../lessons/cdgc/L-CDGC-139.md)
* [L-CDGC-143](../../lessons/cdgc/L-CDGC-143.md)
* [L-CDGC-152](../../lessons/cdgc/L-CDGC-152.md)
* [L-CDGC-159](../../lessons/cdgc/L-CDGC-159.md)
* [L-CDGC-161](../../lessons/cdgc/L-CDGC-161.md)
* [L-CDGC-163](../../lessons/cdgc/L-CDGC-163.md)
* [L-CDGC-164](../../lessons/cdgc/L-CDGC-164.md)
* [L-CDGC-165](../../lessons/cdgc/L-CDGC-165.md)
* [L-CDGC-166](../../lessons/cdgc/L-CDGC-166.md)
* [L-CDGC-169](../../lessons/cdgc/L-CDGC-169.md)
* [L-CDGC-174](../../lessons/cdgc/L-CDGC-174.md)
* [L-CDGC-175](../../lessons/cdgc/L-CDGC-175.md)
* [L-CDGC-177](../../lessons/cdgc/L-CDGC-177.md)
* [L-CDGC-179](../../lessons/cdgc/L-CDGC-179.md)
* [L-CDGC-181](../../lessons/cdgc/L-CDGC-181.md)
* [L-CDGC-184](../../lessons/cdgc/L-CDGC-184.md)
* [L-CDGC-187](../../lessons/cdgc/L-CDGC-187.md)
* [L-CDGC-197](../../lessons/cdgc/L-CDGC-197.md)
* [L-CDGC-210](../../lessons/cdgc/L-CDGC-210.md)
* [L-CDGC-212](../../lessons/cdgc/L-CDGC-212.md)
* [L-CDGC-213](../../lessons/cdgc/L-CDGC-213.md)
* [L-CDGC-216](../../lessons/cdgc/L-CDGC-216.md)
* [L-CDGC-217](../../lessons/cdgc/L-CDGC-217.md)
* [L-CDGC-223](../../lessons/cdgc/L-CDGC-223.md)
* [L-CDGC-225](../../lessons/cdgc/L-CDGC-225.md)
* [L-CDGC-232](../../lessons/cdgc/L-CDGC-232.md)
* [L-CDGC-234](../../lessons/cdgc/L-CDGC-234.md)
