---
type: "IDMC Lesson"
title: "A mapping's IMF lives in bin/@N.bin as JSON text, not a compiled binary"
description: "In a v3 export of a mapping (`.DTEMPLATE.zip`), the file named by `mappingTemplate.json`'s `templateId` holds the mapping definition as text JSON: IMF with `content` and `metadata.$$classInfo`."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-027"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping's IMF lives in bin/@N.bin as JSON text, not a compiled binary

In a v3 export of a mapping (`.DTEMPLATE.zip`), the file named by `mappingTemplate.json`'s `templateId` holds the mapping definition as text JSON: IMF with `content` and `metadata.$$classInfo`. In the exports seen that was `bin/@3.bin`, and `bin/@2.bin` was a preview JPEG. `mappingTemplate.json` `references[]` holds the connection references. Exported user mappings are `fixedConnection:true` and schema-baked, so retargeting one means editing sources, targets and field graphs in the IMF, not only a connection id.

# Evidence

export SUCCESSFUL, file contents inspected; the format was later used to synthesize 11 mappings[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-180](../cdi/L-CDI-180.md)
* [L-CDI-182](../cdi/L-CDI-182.md)
