---
type: "IDMC Lesson"
title: "search_assets: filterSpec.types is stripped server-side; filter by classType (multivalued) and resourceType instead"
description: "The catalog-discovery MCP's tool schema lists filterSpec.types, but the server removes any caller value (SearchRequestBuilder.stripRestrictedFilters), so passing it is a silent no-op."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-140"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# search_assets: filterSpec.types is stripped server-side; filter by classType (multivalued) and resourceType instead

The catalog-discovery MCP's tool schema lists filterSpec.types, but the server removes any caller value (SearchRequestBuilder.stripRestrictedFilters), so passing it is a silent no-op. Constrain by type with filterSpec.classType (fully qualified names, 'in' semantics), e.g. {classType:['com.infa.odin.models.relational.Table'], resourceType:['Snowflake']}; resourceType values look like Oracle, Snowflake, MySql, Postgres, Redshift. Supertype-level intent ('any table', 'any column') is reachable only through NL mode by naming the type in plain words.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
