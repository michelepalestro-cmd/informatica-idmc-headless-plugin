---
type: "IDMC Lesson"
title: "A Structure Parser built on a tuned model has record_PK and record_FK ports that are not model nodes: their stored id is the record root's node id"
description: "When a mapping generator builds a Structure Parser's output groups from the model's nodes, a tuned model's record group also carries `record_PK` (and `record_FK` on child groups), keys CLAIRE adds per record."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-298"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-07"}]
stale_after: "2027-02-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Structure Parser built on a tuned model has record_PK and record_FK ports that are not model nodes: their stored id is the record root's node id

When a mapping generator builds a Structure Parser's output groups from the model's nodes, a tuned model's record group also carries `record_PK` (and `record_FK` on child groups), keys CLAIRE adds per record. They have no node of their own in `rmodel.script`, so a generator that looks every port up by node failed with KeyError 'record_PK'. In a designer-built parser these ports map to the record root's `uniqueId` (the first statementChild of the script), string 255. Add them explicitly with that id when you generate the parser, or the package will not match what the designer produces. Refines [L-CDI-230](../cdi/L-CDI-230.md).

# Evidence

KeyError 'record_PK' in the generator; adding both keys with the root's uniqueId produced a package that imported and ran 27 of 27 documents (2026-10-07)[^evidence]

[^evidence]: Field evidence
