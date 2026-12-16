---
type: "IDMC Lesson"
title: "SAP BAPI/RFC libraries on a Secure Agent: process-engine/ext for CAI, deploy_to_main rdtm folders plus JAVA_LIBS for CDI"
description: "For SAP connectors, place `sapjco3.jar` and `libsapjco3.so` in `<agent_home>/apps/process-engine/ext` (Process Server), and for Data Integration put `libsapnwrfc.so`, `libsapucum.so`, the ICU libraries and `sapnwrfc.ini…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-150"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SAP BAPI/RFC libraries on a Secure Agent: process-engine/ext for CAI, deploy_to_main rdtm folders plus JAVA_LIBS for CDI

For SAP connectors, place `sapjco3.jar` and `libsapjco3.so` in `<agent_home>/apps/process-engine/ext` (Process Server), and for Data Integration put `libsapnwrfc.so`, `libsapucum.so`, the ICU libraries and `sapnwrfc.ini` in `apps/Data_Integration_Server/ext/deploy_to_main/bin/rdtm` and `sapjco3.jar` plus `libsapjco3.so` in `.../deploy_to_main/bin/rdtm-extra/tpl/sap`. Then add to the Data Integration Server Tomcat JRE property `JAVA_LIBS` the value `../bin/rdtm-extra/tpl/sap/sapjco3.jar:../bin/rdtm/javalib/sap/sap-adapter-common.jar` and restart the service. Copy both `ext` trees to every agent in the group and to DR agents (for example with rsync), since agent upgrades do not ship them.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
