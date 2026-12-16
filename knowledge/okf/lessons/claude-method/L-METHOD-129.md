---
type: "IDMC Lesson"
title: "A source, target or transformation that IDMC supports but the generator has no template for: learn its shape from one exemplar mapping, build from it, then add the template to the package"
description: "A session that finds no template for a connector tends to stall, guess, or switch the user to a connector it does know; all three are wrong."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-129"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A source, target or transformation that IDMC supports but the generator has no template for: learn its shape from one exemplar mapping, build from it, then add the template to the package

A session that finds no template for a connector tends to stall, guess, or switch the user to a connector it does know; all three are wrong. The way forward is an exemplar: ask the user for a mapping in the org that already reads or writes that connector in the needed role, or ask them to create one once in the Mapping Designer (one source, one target, saved; it does not need to run). Export it read-only with the v3 export API, read it offline with `core/mapgen/exemplar.py <zip>` (connection reference, typeSystem, objectType, object path, read and write options, runtime attributes, connector-specific attribute objects, the fields as spec tuples, and any transformation class the generator does not build yet), build the spec from that shape (profile `typeSystem`, object path, field tuples, `writerAttrs`, `set` / `advanced`, or a `generic` node), prove it with one run, and then enrich the package: the connector's row in the Mapping Fast Path, a placeholder-only example spec in `core/mapgen/examples/connectors/`, and a lesson. Steps in the Mapping Fast Path section 7.0.

# Evidence

A session asked for a flat-file to new flat-file passthrough found no file-target template and fell back to another connector; built on the user's own file connection, the same pipeline ran natively in IDMC (189/189 rows). A reader of the shared KB confirmed that pointing the session at an existing or newly made mapping with the connector unblocks it for any connector the package has not templated (2026-11-03)[^evidence]

[^evidence]: Field evidence
