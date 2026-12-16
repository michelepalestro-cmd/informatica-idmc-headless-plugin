---
type: "IDMC Lesson"
title: "Migrate CDGC between orgs: recreate, scan serially, rebuild the glossary, purge legacy, retest CLAIRE"
description: "CDGC does not travel in the v3 package (L-CDGC-071)."
tags: ["cdgc", "process"]
x-idmc-id: "L-CDGC-104"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Migrate CDGC between orgs: recreate, scan serially, rebuild the glossary, purge legacy, retest CLAIRE

CDGC does not travel in the v3 package ([L-CDGC-071](../cdgc/L-CDGC-071.md)). In the target: recreate each catalog source with the same name (multipart create with custom and endOfLife, connection and RE ids remapped); select the agent's Metadata services only for the scan window; scan one source at a time and link terms after each; recreate glossary domains, terms, links, curated descriptions and classifications through data360 content from a read-only export of the source org; purge legacy sources that duplicate asset names; deselect the services; retest CLAIRE after the index settles. Plan the UI steps (definition deletes) and known gaps (legacy connection types) up front.

# Evidence

5 sources, 33 terms, 42 links, 6 classifications and 11 descriptions rebuilt in a target org; scans COMPLETED or PARTIAL_COMPLETED[^evidence]

[^evidence]: Field evidence
