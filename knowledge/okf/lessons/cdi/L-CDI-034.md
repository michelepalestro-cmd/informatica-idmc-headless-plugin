---
type: "IDMC Lesson"
title: "The synthesized DTEMPLATE package layout"
description: "The outer zip holds `Explore/<project>/<folder>/<name>.DTEMPLATE.zip`, `exportMetadata.v2.json` and `exportPackage.chksum`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-034"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The synthesized DTEMPLATE package layout

The outer zip holds `Explore/<project>/<folder>/<name>.DTEMPLATE.zip`, `exportMetadata.v2.json` and `exportPackage.chksum`. The inner zip holds: - `mappingTemplate.json`: `[{"@type":"mappingTemplate","id":"@1","name","assetFrsGuid":"<22-char guid>","templateId":"@2","documentType":"MAPPING","fixedConnection":true,"valid":true,"references":[{"@type":"reference","refObjectId":"@<conn guid>","refType":"connection"}]}]`; - `fileRecord.json`: `[{"@type":"fileRecord","id":"@2","type":"IMFOBJECT","size":<n>,"additionalInfo":"com.informatica.metadata.template.common.Template"}]`; - `bin/@2.bin` (the IMF JSON) and `metadata.meta`. `exportMetadata.v2.json` lists the DTEMPLATE (`objectRefs` = connection guids), the Project, the Folder, and each Connection (`path "/SYS"`, `repoInfo.repoHandle` = its v2 id).

# Evidence

every generated package imported SUCCESSFUL[^evidence]

[^evidence]: Field evidence
