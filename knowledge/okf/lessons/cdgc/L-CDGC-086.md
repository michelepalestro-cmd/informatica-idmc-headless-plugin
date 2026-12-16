---
type: "IDMC Lesson"
title: "Column-level CDI lineage: an IICS source, physical sources and connection assignment"
description: "Catalog the physical systems (e.g."
tags: ["cdgc", "recipe", "422", "500"]
x-idmc-id: "L-CDGC-086"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-159.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Column-level CDI lineage: an IICS source, physical sources and connection assignment

Catalog the physical systems (e.g. PostgreSQL and BigQuery sources with Metadata Extraction, Data Profiling and Data Classification) and an IICS source over the project's Data Integration assets with Lineage Discovery ([L-CDGC-029](../cdgc/L-CDGC-029.md)). In MCC > Configure > Lineage for the IICS source, accept CLAIRE's connection-assignment recommendations (the UI calls `POST .../ccgf-contentv2/api/v1/assignment/recommendation/catalog-source`; scores of 71-100% seen) or assign connections by hand. Result: column-level lineage source table > mapping task > landing table > next task > raw table. A "Lineage Discovery Filter Config" group (`Filter Pivot` Include, `Filter Type` "Catalog Source Name", `Filter Value` = source names) limits which sources it stitches to (set by PUT; effect not recorded). After the IICS source is scanned in a new org, its task references to source and target connections can stay unresolved (`core.resolvedStatus` empty, CLAIRE answering '0 upstream assets'). The pending fix is an asset of class `core.ConnectionAssignmentRecommendation` (find it with an Elasticsearch `term` on `core.classType`) that names the target catalog source, a score (100 seen), the number of objects it covers (966 seen) and action NONE. The accept call is `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/assignment/connectionAssignment?operationType=ASSIGN` (live: 422 for a malformed body, 500 for a bogus twin); a body shape read from the catalog UI bundle and not yet executed is `{sourceRootAsset:{externalId, origin, location}, targetRootAsset:[{externalId, origin, isCaseSensitive, location}], initialAssignment:true, modifyAssignment:false}` (UNASSIGN reverses), with candidates from `GET .../ccgf-catalog-source-management/api/v2/connections/endpointsQuery/<referenceDataSourceId>?recommendations=true` (an Elasticsearch query to run on the search API). Until that is proven, accept in the UI: Metadata Command Center > Explore > Catalog Sources > click the ROW of the IICS source (not its name) > right pane 'Related Catalog Sources' > the recommendation card ('1 Pending', '100 % Recommendation') > Accept; then re-run Lineage Discovery headless and check `core.resolvedStatus`. A Lineage Discovery run can also auto-accept ([L-CDGC-140](../cdgc/L-CDGC-140.md)), which is necessary but not sufficient for job-level lineage ([L-CDGC-148](../cdgc/L-CDGC-148.md)). Was believed 2026-09-30; overturned by [L-CDGC-159](../cdgc/L-CDGC-159.md).

# Evidence

Lineage rendered end to end on a landing table (screenshot evidence); the recommendation asset read over search, the accept route 422 against 500 for its bogus twin, and the card path walked by a browser harness (2026-09-29/30)[^evidence]

[^evidence]: Field evidence
