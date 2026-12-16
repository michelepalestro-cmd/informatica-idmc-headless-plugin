---
type: "IDMC Lesson"
title: "Package edits did not retarget a mapping to a different connector type"
description: "A mapping cloned through an export package kept its original source/target connection binding after the package was edited to point at a different connector type (one cloud warehouse to another)."
tags: ["cdi", "wall"]
x-idmc-id: "L-CDI-031"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Package edits did not retarget a mapping to a different connector type

A mapping cloned through an export package kept its original source/target connection binding after the package was edited to point at a different connector type (one cloud warehouse to another). Retargeting an existing mapping across connector types was not achieved headless and was not retested after the IMF format became understood. Synthesize a new mapping for the other adapter ([L-CDI-033](../cdi/L-CDI-033.md)), or author it once in the UI.

# Evidence

the compiled definitions of 22 cloned "twin" mappings still referenced only the original warehouse connection[^evidence]

[^evidence]: Field evidence
