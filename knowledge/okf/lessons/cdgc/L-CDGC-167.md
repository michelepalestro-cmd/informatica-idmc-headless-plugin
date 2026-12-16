---
type: "IDMC Lesson"
title: "Stitch a mapping's SharePoint connection to the SharePoint catalog source: MERGE its reference onto the Site"
description: "An IICS catalog source can name a connection reference after the connection's v2 id instead of its name (`<iicsSourceId>_<connId>://<connId>~core.DataSource`), so list references by `core.reference` and class `core.Data…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-167"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stitch a mapping's SharePoint connection to the SharePoint catalog source: MERGE its reference onto the Site

An IICS catalog source can name a connection reference after the connection's v2 id instead of its name (`<iicsSourceId>_<connId>://<connId>~core.DataSource`), so list references by `core.reference` and class `core.DataSource`, not by connection name. MERGE-assign it ([L-CDGC-159](../cdgc/L-CDGC-159.md)) to the SharePoint catalog source's Site: target `{"externalId": "<spSourceId>://<site title>~com.infa.odin.models.file.sharepoint.Site", "origin": "<spSourceId>", "isCaseSensitive": false, "location": "<spSourceId>://<spSourceId>/<site title>"}`. Lineage then reads SharePoint document library > mapping task > warehouse table, with the library resolved to the catalog's own asset.

# Evidence

job COMPLETED; the table's lineage walk showed the library (SharePoint source) feeding the mapping task that writes it[^evidence]

[^evidence]: Field evidence
