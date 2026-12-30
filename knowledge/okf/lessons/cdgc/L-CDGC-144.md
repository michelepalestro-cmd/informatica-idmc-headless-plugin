---
type: "IDMC Lesson"
title: "Catalog DQ rule occurrences are RuleInstance assets: find them by class, delete them with the content API"
description: "A rule occurrence accepted from a CLAIRE recommendation (or created in the asset's Data Quality tab) is an asset of class `com.infa.ccgf.models.governance.RuleInstance` with external id `DQO-<n>`, name `DQREC_<column>_<…"
tags: ["cdgc", "works"]
x-idmc-id: "L-CDGC-144"
x-idmc-kind: "WORKS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog DQ rule occurrences are RuleInstance assets: find them by class, delete them with the content API

A rule occurrence accepted from a CLAIRE recommendation (or created in the asset's Data Quality tab) is an asset of class `com.infa.ccgf.models.governance.RuleInstance` with external id `DQO-<n>`, name `DQREC_<column>_<dimension>_<rule>` and a `core.location` under the column it scores. Search on `core.classType` lists them (term queries on the name do not). `DELETE /data360/content/v1/assets/<identity>?scheme=internal` returns 201 'Asset ... deleted' and the asset leaves search within seconds; re-run the source's Data Quality capability to re-aggregate the DQResult scores. The DQ score read (`dataQuality` segment) returns only the per-dimension DQResult objects, not the instances.

# Evidence

6 RuleInstances deleted, verified absent from search (2026-09-30)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-082](../cdgc/L-CDGC-082.md)
