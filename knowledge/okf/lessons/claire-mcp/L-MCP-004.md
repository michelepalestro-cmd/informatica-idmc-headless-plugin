---
type: "IDMC Lesson"
title: "The April 2026 managed catalog: five servers and eleven actions (argument reference)"
description: "Address Verification: verify_address (validate, standardize, geocode; persists nothing)."
tags: ["claire-mcp", "route"]
x-idmc-id: "L-MCP-004"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The April 2026 managed catalog: five servers and eleven actions (argument reference)

Address Verification: verify_address (validate, standardize, geocode; persists nothing). CDGC Metadata Search: search_metadata (knowledgeQuery, a natural-language string) and get_asset_details (id, scheme; includes lineage, profile and descriptions). Customer Identification: search_master_record (fuzzy match to a business id) and get_master_record_details (the golden record). Data Provisioning: list_data_collections (limit, search), list_delivery_targets (id, segments; returns collection detail, not targets) and checkout_data_order (dataCollectionId, justification, targetRef; raises a governed access request). Job Management: run_mapping_task, get_job_status, stop_running_job (CDI jobs only, not CAI instances). In September these appear as the contexts dqverifyaddress, cdgcsearchmetadata, searchcustomer, dataprovisioning and jobmanagement among 19 servers.

# Evidence

Vendor guide 'Getting Started with Informatica MCP Servers - Headless Data Management' (April 2026) pp.7-8[^evidence]

[^evidence]: Field evidence
