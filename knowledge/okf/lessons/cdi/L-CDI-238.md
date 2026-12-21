---
type: "IDMC Lesson"
title: "Drive Gold from the master entity, not from the documents, so a missing document shows as 'waiting' instead of nothing"
description: "A Gold mapping whose source is the checked document lines produces no row for an entity whose documents have not arrived, so the page loses it."
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-238"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Drive Gold from the master entity, not from the documents, so a missing document shows as 'waiting' instead of nothing

A Gold mapping whose source is the checked document lines produces no row for an entity whose documents have not arrived, so the page loses it. Make the source the master list (for example every CRM opportunity) LEFT JOINed to the Silver lines in the source query; in the Aggregator a COUNT of a line key is then 0 for an entity without documents, and the decision Expression can say WAITING FOR <document> (or WRITE <reply> when only the first document came). Together with a starting point (a config row the reset sets to now, and a file-list view that only keeps files modified since then, joined into every Silver read), the same mappings give a clean demo start, a staged arrival one document at a time, and the full picture, with no special code paths.

# Evidence

6 entities: reset -> 6 waiting; first document -> 1 'write the reply'; second -> 1 'fix'; all -> 6/6 expected decisions[^evidence]

[^evidence]: Field evidence
