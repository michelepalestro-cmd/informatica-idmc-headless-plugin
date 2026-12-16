---
type: "IDMC Lesson"
title: "Small, stable engine sets"
description: "Catalog plus data integration ran cleanly on 8 services: Data Integration Server, Connector Service, Metadata Foundation, Metadata Platform, Database Ingestion, Mass Ingestion, Common Integration Components, OpsInsights…"
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-047"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Small, stable engine sets

Catalog plus data integration ran cleanly on 8 services: Data Integration Server, Connector Service, Metadata Foundation, Metadata Platform, Database Ingestion, Mass Ingestion, Common Integration Components, OpsInsights collector. Governance-only work needs Data_Integration_Server, Connector_Service, Metadata_Foundation_Agent and Metadata_Platform_Service (load fell from 65 to 14 after trimming the rest). A CDI-only base is Data_Integration_Server, Connector_Service, Common_Integration_Components and OpsInsightsDataCollector, plus MassIngestionRuntime/Database_Ingestion for CDC.

# Evidence

All 8 engines RUNNING after a rebuild (2026-06-26); load 65 -> 14 (2026-07-26)[^evidence]

[^evidence]: Field evidence
