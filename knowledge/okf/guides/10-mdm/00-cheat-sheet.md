---
type: "IDMC Cheat Sheet"
title: "Mastering data (MDM SaaS / Business 360): cheat sheet"
description: "Turn duplicate or conflicting records into one trusted master record per real-world thing, natively in MDM SaaS (Business 360, Customer 360) or as IDMC mappings over a warehouse table: use this whenever a user asks to master a table, load or search MDM records, or tune match and merge."
tags: ["mdm", "cheat-sheet"]
x-idmc-id: "G:10-mdm/00-cheat-sheet"
x-idmc-source: "knowledge/10-mdm/README.md"
generated: {"by": "idmc-mp/kb"}
sources: [{"id": "source", "resource": "knowledge/10-mdm/README.md", "title": "Source document (edit this, then rebuild)"}]
---

# Mastering data (MDM SaaS / Business 360): cheat sheet

Turn duplicate or conflicting records into one trusted master record per real-world thing, natively in MDM SaaS
(Business 360, Customer 360) or as IDMC mappings over a warehouse table: use this whenever a user asks to master a
table, load or search MDM records, or tune match and merge.

**Start with:** the `idmc-mdm` skill; read with `toolkit/lib/idmc_session.py` (its command line only reads; MDM writes are hand-built, see the skill's Tools); open
[01 MDM SaaS: Runtime vs Design](../../../10-mdm/01-mdm-saas-runtime-vs-design.md) first (for a warehouse table with no MDM SaaS model,
[05 Mastering a table](../../../10-mdm/05-mastering-a-table-repeatable-playbook.md), and `/informatica-idmc-headless:clean-data` for a duplicate clean-up).
No MDM or DQ licence and a customer file? [Customer master from a CSV](../../../../toolkit/demos/customer_master_csv/README.md)
cleans, deduplicates and assigns customer ids with plain CDI mappings.

**The law:** the runtime plane on `<pod>-mdm.<domain>` (pod label + `-mdm`, no `/saas`) is headless; model design,
source systems, match models and survivorship have no documented route, but the console's own metadata API saves them and
jobs start over REST (L-MDM-002, L-MDM-004, L-MDM-132, L-MDM-133). MDM runs in the pod, not on a Secure Agent (L-MDM-001).

## What works (headless)

| Task | How (exact route/tool/command) | Lesson |
|---|---|---|
| Authenticate | identity Login, `jwt/Token?client_id=cdlg_app`, then Bearer JWT + `IDS-SESSION-ID` + `X-INFA-ORG-ID`; re-mint at ~25 min | L-MDM-003 |
| Prove an entity is live | ingest POST gate with an invalid body: 404 "metadata ... cannot be found" until live, then 201/400; a fake entity name must stay 404 | L-MDM-008 |
| Ingest a source record | `POST .../business-entity/public/api/v1/entity/<runtimeId>?sourceSystem=<src>`, bare field map, `trustScore` as a string -> 201 | L-MDM-019 |
| Search and export | `POST .../search/public/api/v1/search` `{"search":"*","entityType":...,"recordOffset":..,"recordsToReturn":1000}`; union of queries past 10,000 | L-MDM-025 |
| Soft-delete records | `DELETE .../entity/<be>/<id>?sourceSystem=<src>`; bulk in waves of ~6 parallel calls (~500/min) | L-MDM-029, L-MDM-070 |
| Reference 360 search | `POST .../rdm-service/external/v1/search` (validator reached) | L-MDM-026 |
| Clone design objects | v3 export/import package (BUSINESS_ENTITY, MDM_SRC_SYSTEM, REFERENCE_ENTITY, RULE_SPECIFICATION), multipart upload | L-MDM-013, L-MDM-014 |
| Read or save model objects | `toolkit/lib/idmc_mdm.py get / save <type>` on `/metadata/api/v2/objects/<type>` (undocumented) | L-MDM-132 |
| Start and follow a job | `toolkit/lib/idmc_mdm.py run / status` on `/job/public/api/v1/jobInstance/<process type>` | L-MDM-133 |
| Load in bulk | mapping with the FEP connector -> taskflow -> ingress job: 200,000 records in 743 s | L-MDM-136, L-MDM-139 |
| Export in bulk | FEP source mapping -> taskflow -> Egress job: 276,222 records in 312 s | L-MDM-151 |
| Join or split records | `POST .../business-entity/public/api/v1/entity-group/<entity>[/<businessId>]`, up to 10 records | L-MDM-155 |
| Try match rules in seconds | `POST .../match-ng-pair-gen/public/api/v1/searchmatch/<entity>?matchmodel=<id>&version=1` | L-MDM-156 |
| Load a list under a record | second FEP target `<entity>.<Group>`, `<Group>_parentId` = parent's source key | L-MDM-154, L-MDM-161 |
| Fuzzy master lookup | Customer Identification MCP: `search_master_record`, `get_master_record_details` (documented) | L-MDM-027 |
| Master a warehouse table with IDMC | parameterized CDI mappings: Cleanse/Verifier -> match on sorted input with variable ports -> sorted-Aggregator survivorship -> Router to a steward queue; one taskflow | L-MDM-075, L-MDM-081 |

## What doesn't work, and the workaround

| Wall | Workaround | Lesson |
|---|---|---|
| The documented deploy and publish shapes answer `404 CMN00005` | the console's metadata API; prove the model with the ingest gate | L-MDM-132, L-MDM-007 |
| A job has no definition yet | Business 360 Console: New > Jobs > Match and Merge > Save > Run (headed browser to automate) | L-MDM-036, L-MDM-133 |
| Job runs are invisible to headless signals | My Jobs (`/ui-config-app/main/jobs`) is the ground truth | L-MDM-018 |
| Design GUID in the record path: 404 "cannot be found during load" | use the runtime id (for example `c360.person`) | L-MDM-006 |
| `.../entity/<be>/search` 404/405/403 | `/search/public/api/v1/search` or the MCP fuzzy match | L-MDM-028 |
| Native MDM not licensed or not ready | warehouse stand-in per domain; cut over after a zero-drift reconcile | L-MDM-050, L-MDM-051 |
| Product 360 Cloud Edition (PIM) has no REST API | check privileges for `p360` first; it is a different product | L-MDM-055 |

## Fastest safe path

1. Prove the org and the MDM host; read entitlement from privileges, roles and `MDM_*` objects, not `products[]`.
   Read-back: the privilege list (L-MDM-011).
2. Classify the dataset (entity, registry, versioned asset, definition, event) and its grain. Read-back: duplicate groups
   per candidate key, by real scope (L-MDM-077).
3. Measure first: do sources diverge, do keys collide, are match keys filled. Read-back: divergence and collision counts
   (L-MDM-045, L-MDM-044, L-MDM-088).
4. Native MDM: model, rank every source, set survivorship and DQ, publish the match model, all before the first load.
   Read-back: the console receipt (L-MDM-039, L-MDM-097 (reported), L-MDM-098 (reported)).
5. Gate the model with the ingest POST + fake-entity control. Read-back: 201 or validation 400 vs fake 404 (L-MDM-008).
6. Ingest one real record and read it back to prove field names; then bulk with a tally and checkpoint (ingest is not
   idempotent). Read-back: submitted/ok/failed counts (L-MDM-046, L-MDM-022, L-MDM-033).
7. Run Match and Merge in the console (16-25 min whatever the size). Read-back: My Jobs Success (L-MDM-036, L-MDM-037).
8. Check search is indexed, then export and reconcile. Read-back: export union count = entity count (L-MDM-031,
   L-MDM-025).
9. Warehouse path: pilot one scope, size it (rows/s, jobs, memory), then fan out incrementally. Read-back: gates pass on
   the published table, one golden owner per scope (L-MDM-090, L-MDM-085, L-MDM-079).

## Top traps

- Keys proven on invented records split real entities -> run them on real source records, on files, first (L-MDM-163).
- Several sources in one ingress job -> all filed under one source, ranking is dead -> one job per source (L-MDM-162).
- 404 "metadata with GUID ... cannot be found during load" on a live runtime -> design GUID used -> runtime id
  (L-MDM-006).
- 403 on `GET entity/<be>/<id>` -> access check runs before the lookup, proves nothing; `data360/mdm/.../businessEntities`
  200 is a fake (L-MDM-009).
- 400 "not allowed by the data model" -> body wrapped in `fields`/`attributes`/`record`; 400 "Enter a valid [null]" ->
  integer `trustScore` (L-MDM-020).
- A retried POST creates new master ids -> ingest is not idempotent -> tally and reconcile first (L-MDM-022).
- 404 `MigrationSvc_025` on import -> JSON content type -> multipart/form-data (L-MDM-014).
- 400 "Missing required parameter sourceSystem" on delete -> add `?sourceSystem=` (L-MDM-070).
- Search shows "No records found" after successful MatchMerge -> Search Reindex job stuck -> check My Jobs (L-MDM-031).
- Records loaded before the match model was published never match -> Publish and Regenerate Match Keys (L-MDM-097 (reported)).
- Surname + street-number key merges a household -> add the first initial; change every copy of the key, app included
  (L-MDM-072, L-MDM-073).
- Fuzzy address rules collapse distinct records on degenerate addresses -> deterministic business key first (L-MDM-044,
  L-MDM-075).
- Logic as a long Source query is not mastering, and IDMC decisions nobody reads change nothing -> transformations, and
  prove each output has a consumer (L-MDM-081, L-MDM-087).
- Calling a SQL dedup layer "golden record" or "MDM" -> say trusted curated layer (L-MDM-052).
- One 0.90 threshold looked 77 % precise but hid classes from 100 % down to 2.5 % -> hand-check each match class and
  auto-merge only the classes that clear the bar (L-MDM-121).
- Address matching inside one source mostly pairs distinct records -> two ids from one source are two entities; compare
  ids by raw bytes (L-MDM-122, L-MDM-123).
- Survivor keeps old values when the loser is newer -> rank per field, then recency; store the winning source per field
  (L-MDM-125). A pair-merge tool run on groups writes competing survivors -> merge clusters (L-MDM-126).
- Merged records come back or old ids stop resolving -> check the merge invariants daily (L-MDM-127); re-key retired
  ids one-to-one only (L-MDM-128).
- Blocking on one coarse key explodes into hundreds of millions of pairs -> union of tighter blocks, proven lossless
  (L-MDM-124).

- A minimum or maximum rule goes before the quality downgrade -> a bad value can win -> ranking plus a check, or refuse it
  before the load (L-MDM-166 (documented)).
- Router used like `elif` -> rows are duplicated -> conditions that exclude each other (L-CDI-341).

## Go deeper

- [01 Runtime vs design](../../../10-mdm/01-mdm-saas-runtime-vs-design.md): hosts, auth, runtime id, the deploy gate, entitlement.
- [02 Records](../../../10-mdm/02-mdm-records-ingest-search-export-cleanup.md): ingest, search and export past 10,000, soft deletes, caps.
- [03 Business 360 modeling & match-merge](../../../10-mdm/03-business-360-modeling-match-merge.md): design clicks, jobs, survivorship, stand-in.
- [04 P360 vs MDM SaaS & licensing](../../../10-mdm/04-p360-vs-mdm-saas-licensing-notes.md): which product, record licensing, metering.
- [05 Mastering a table](../../../10-mdm/05-mastering-a-table-repeatable-playbook.md): archetypes, the ten steps, acceptance gates.
- [06 Set up MDM headless, end to end](../../../10-mdm/06-set-up-mdm-headless-end-to-end.md): the whole road from an empty org to a bulk load, with its gates.
- [07 From SQL and Python to CDI and MDM](../../../10-mdm/07-from-sql-and-python-to-cdi-and-mdm.md): every feature as code, both ways, with a worked example.
- [lessons.md](../../../10-mdm/lessons.md): every MDM lesson with evidence; grep it before any call.

# Lessons cited

* [L-CDI-341](../../lessons/cdi/L-CDI-341.md)
* [L-MDM-001](../../lessons/mdm/L-MDM-001.md)
* [L-MDM-002](../../lessons/mdm/L-MDM-002.md)
* [L-MDM-003](../../lessons/mdm/L-MDM-003.md)
* [L-MDM-004](../../lessons/mdm/L-MDM-004.md)
* [L-MDM-006](../../lessons/mdm/L-MDM-006.md)
* [L-MDM-007](../../lessons/mdm/L-MDM-007.md)
* [L-MDM-008](../../lessons/mdm/L-MDM-008.md)
* [L-MDM-009](../../lessons/mdm/L-MDM-009.md)
* [L-MDM-011](../../lessons/mdm/L-MDM-011.md)
* [L-MDM-013](../../lessons/mdm/L-MDM-013.md)
* [L-MDM-014](../../lessons/mdm/L-MDM-014.md)
* [L-MDM-018](../../lessons/mdm/L-MDM-018.md)
* [L-MDM-019](../../lessons/mdm/L-MDM-019.md)
* [L-MDM-020](../../lessons/mdm/L-MDM-020.md)
* [L-MDM-022](../../lessons/mdm/L-MDM-022.md)
* [L-MDM-025](../../lessons/mdm/L-MDM-025.md)
* [L-MDM-026](../../lessons/mdm/L-MDM-026.md)
* [L-MDM-027](../../lessons/mdm/L-MDM-027.md)
* [L-MDM-028](../../lessons/mdm/L-MDM-028.md)
* [L-MDM-029](../../lessons/mdm/L-MDM-029.md)
* [L-MDM-031](../../lessons/mdm/L-MDM-031.md)
* [L-MDM-033](../../lessons/mdm/L-MDM-033.md)
* [L-MDM-036](../../lessons/mdm/L-MDM-036.md)
* [L-MDM-037](../../lessons/mdm/L-MDM-037.md)
* [L-MDM-039](../../lessons/mdm/L-MDM-039.md)
* [L-MDM-044](../../lessons/mdm/L-MDM-044.md)
* [L-MDM-045](../../lessons/mdm/L-MDM-045.md)
* [L-MDM-046](../../lessons/mdm/L-MDM-046.md)
* [L-MDM-050](../../lessons/mdm/L-MDM-050.md)
* [L-MDM-051](../../lessons/mdm/L-MDM-051.md)
* [L-MDM-052](../../lessons/mdm/L-MDM-052.md)
* [L-MDM-055](../../lessons/mdm/L-MDM-055.md)
* [L-MDM-070](../../lessons/mdm/L-MDM-070.md)
* [L-MDM-072](../../lessons/mdm/L-MDM-072.md)
* [L-MDM-073](../../lessons/mdm/L-MDM-073.md)
* [L-MDM-075](../../lessons/mdm/L-MDM-075.md)
* [L-MDM-077](../../lessons/mdm/L-MDM-077.md)
* [L-MDM-079](../../lessons/mdm/L-MDM-079.md)
* [L-MDM-081](../../lessons/mdm/L-MDM-081.md)
* [L-MDM-085](../../lessons/mdm/L-MDM-085.md)
* [L-MDM-087](../../lessons/mdm/L-MDM-087.md)
* [L-MDM-088](../../lessons/mdm/L-MDM-088.md)
* [L-MDM-090](../../lessons/mdm/L-MDM-090.md)
* [L-MDM-097](../../lessons/mdm/L-MDM-097.md)
* [L-MDM-098](../../lessons/mdm/L-MDM-098.md)
* [L-MDM-121](../../lessons/mdm/L-MDM-121.md)
* [L-MDM-122](../../lessons/mdm/L-MDM-122.md)
* [L-MDM-123](../../lessons/mdm/L-MDM-123.md)
* [L-MDM-124](../../lessons/mdm/L-MDM-124.md)
* [L-MDM-125](../../lessons/mdm/L-MDM-125.md)
* [L-MDM-126](../../lessons/mdm/L-MDM-126.md)
* [L-MDM-127](../../lessons/mdm/L-MDM-127.md)
* [L-MDM-128](../../lessons/mdm/L-MDM-128.md)
* [L-MDM-132](../../lessons/mdm/L-MDM-132.md)
* [L-MDM-133](../../lessons/mdm/L-MDM-133.md)
* [L-MDM-136](../../lessons/mdm/L-MDM-136.md)
* [L-MDM-139](../../lessons/mdm/L-MDM-139.md)
* [L-MDM-151](../../lessons/mdm/L-MDM-151.md)
* [L-MDM-154](../../lessons/mdm/L-MDM-154.md)
* [L-MDM-155](../../lessons/mdm/L-MDM-155.md)
* [L-MDM-156](../../lessons/mdm/L-MDM-156.md)
* [L-MDM-161](../../lessons/mdm/L-MDM-161.md)
* [L-MDM-162](../../lessons/mdm/L-MDM-162.md)
* [L-MDM-163](../../lessons/mdm/L-MDM-163.md)
* [L-MDM-166](../../lessons/mdm/L-MDM-166.md)
