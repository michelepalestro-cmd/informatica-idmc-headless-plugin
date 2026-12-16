---
type: "IDMC Lesson"
title: "CLAIRE GPT lineage answers walk job-level and SaaS hops, and curated edges, once the integration lineage is set up"
description: "Downstream lineage of a warehouse table or view returns the dependent views with a LINEAGE card."
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-128"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-27"}]
stale_after: "2027-02-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT lineage answers walk job-level and SaaS hops, and curated edges, once the integration lineage is set up

Downstream lineage of a warehouse table or view returns the dependent views with a LINEAGE card. Upstream lineage now also walks past the warehouse, once three things exist: a Data Integration (IICS) catalog source scanned with Lineage Discovery, its connection references MERGEd onto the physical sources, and curated edges for the hops no scanner draws. 'Show the upstream lineage of the Snowflake view <view>' answered in 75 s with 4 upstream assets over 4 hops: the table, then the MappingTaskInstance that loads it, then the mapping's input DataSet (a SharePoint library reference), then the Salesforce Object, reached through a curated MANUAL edge. The task read connection objects (a library and a file), not a custom SQL query; with custom-query tasks the same prompts still answered '0 upstream assets' after auto-accepted assignments ([L-CDGC-148](../cdgc/L-CDGC-148.md)). Without the setup, job-level, SaaS and source-database lineage answered 'no lineage' or '0 upstream assets'. 'What is the downstream impact if <table> changes' answered 'Lineage is not created' for a table that no current mapping writes (a stale table left in the catalog), so ask impact questions about tables on the live path. Supersedes [L-MCP-107](../claire-mcp/L-MCP-107.md): the job and SaaS hops are now proven, including curated edges.

# Evidence

View-to-view lineage 2 of 2 and a 25-asset upstream lineage (2026-10-01). A 4-hop upstream answer through a mapping task, a library reference and a curated Salesforce edge in 75 s; an impact question on a stale table answered 'Lineage is not created' (2026-10-27)[^evidence]

[^evidence]: Field evidence
