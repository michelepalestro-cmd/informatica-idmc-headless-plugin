---
type: "IDMC Lesson"
title: "Lesser-known process XQuery utilities: getCatalogResource, getUserName, getAssetName, iif, toJSON/toXML"
description: "Functions in namespace `urn:activevos:spi:functions:utilities` used in working processes: `util:getCatalogResource(<catalog location>)` returns a resource from the agent process engine's catalog as XML; `util:getUserNam…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-208"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Lesser-known process XQuery utilities: getCatalogResource, getUserName, getAssetName, iif, toJSON/toXML

Functions in namespace `urn:activevos:spi:functions:utilities` used in working processes: `util:getCatalogResource(<catalog location>)` returns a resource from the agent process engine's catalog as XML; `util:getUserName()`, `util:getAssetName()` (the running process name), `util:getOrganizationId()`; `util:iif(<cond>, <then>, <else>)`; `util:toJSON(util:parseXML($s)/*)` turns an XML string into JSON text; `util:toXML($node)` serializes a node (useful for HTML e-mail bodies); `util:parseJSON`, `util:simplifyXml`. Attachment helpers: `sff:getAttachmentName`, `sff:getAttachmentSize`, `sff:getAttachmentContentType`, `sff:getAttachmentProperty`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
