---
type: "IDMC Lesson"
title: "A mapping's `bin` entry is editable IMF JSON, not an opaque blob"
description: "In the exports inspected in September, the DTEMPLATE entry `bin/@<n>.bin` held IMF JSON text, and the connection references sit in `mappingTemplate.json` `references[]`, so cloning and repointing a mapping is mechanical…"
tags: ["migration", "overturned"]
x-idmc-id: "L-MIG-029"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping's `bin` entry is editable IMF JSON, not an opaque blob

In the exports inspected in September, the DTEMPLATE entry `bin/@<n>.bin` held IMF JSON text, and the connection references sit in `mappingTemplate.json` `references[]`, so cloning and repointing a mapping is mechanically possible; schema-bound mappings still need consistent field arrays. An MI or DBMI task's `.dat` is plain JSON too. Supersedes [L-MIG-065](../migration/L-MIG-065.md).

# Evidence

package inspection (2026-09-22); connection swap ran (2026-08-19); mappings synthesized and imported (2026-09-29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MIG-065](../migration/L-MIG-065.md)
