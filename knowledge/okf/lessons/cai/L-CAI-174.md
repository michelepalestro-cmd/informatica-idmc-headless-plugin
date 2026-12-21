---
type: "IDMC Lesson"
title: "MIME types and root elements for guides, process objects and taskflows"
description: "Besides `application/xml+process`, `+connection` and `+businesssconnector`, the repository uses `application/xml+screenflow` for GUIDE (Entry root `<avosScreenflow>`), `application/xml+processobject` for PROCESS_OBJECT…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-174"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MIME types and root elements for guides, process objects and taskflows

Besides `application/xml+process`, `+connection` and `+businesssconnector`, the repository uses `application/xml+screenflow` for GUIDE (Entry root `<avosScreenflow>`), `application/xml+processobject` for PROCESS_OBJECT (root `<processObject>` in namespace `http://schemas.active-endpoints.com/appmodules/screenflow/2011/06/avosHostEnvironment.xsd`) and `application/xml+taskflow` for TASKFLOW (root `<taskflow>`). Other namespaces in the Entry XML: process/guide `.../screenflow/2010/10/avosScreenflow.xsd`, repository `.../repository/2010/10/avrepository.xsd`, connection `http://schemas.informatica.com/socrates/data-services/2014/04/avosConnections.xsd`, connector `.../2014/05/business-connector-model.xsd`, connector descriptor `.../appmodules/screenflow/2014/04/avosConnectors.xsd`. Refines [L-CAI-021](../cai/L-CAI-021.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
