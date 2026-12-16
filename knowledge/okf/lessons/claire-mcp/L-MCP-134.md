---
type: "IDMC Lesson"
title: "Catalog Discovery and data_explore contract from the vendor's own Claude skill: internal ids, segments, mandatory external_id, ASCII prompts"
description: "`search_assets` takes `query` (required; `*` for the whole catalog), `mode` (`KEYWORD` by default, `NL` as fallback), `filterSpec` (for example classType and resourceType), `aggregationSpec` (at most one, 20 buckets), `…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-134"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog Discovery and data_explore contract from the vendor's own Claude skill: internal ids, segments, mandatory external_id, ASCII prompts

`search_assets` takes `query` (required; `*` for the whole catalog), `mode` (`KEYWORD` by default, `NL` as fallback), `filterSpec` (for example classType and resourceType), `aggregationSpec` (at most one, 20 buckets), `sortSpec` (at most two), `from` and `size` (default 20). `get_asset_details` takes `assetIdentity`, `identityType` and `segments[]`: use the internal UUID from search with the default `INTERNAL` type, because an `EXTERNAL` id carries a `~classType` suffix the API rejects with 400. Segments are `summary` (default), `selfAttributes` (view SQL in sourceStatementText, row counts, business name), `stakeholdership`, `glossary` (curationStatus ACCEPTED, INFERRED or REJECTED), `hierarchy` (columns, PK, FK), `neighborhood` (core.PKFK joins, glossary and DQ-rule links, RelatedTo; it excludes DataFlow lineage, ParentChild and ClassifiedAs) and `dataClassification`; batch the segments you need into one call. For `data_explore`, authenticate first (`authenticate`, then `complete_authentication`; the token is a flat 60 minutes with no refresh), always send `external_id` (or `external_ids`) exactly as search returned it, because without it the tool returns empty frames with no error, and rewrite the user's question into a resolved instruction (exact columns, member lists, date range) in ASCII only: em-dashes and angle brackets trip the input validator. Its issues[].code values are term_not_found, term_not_wired, ambiguous_term, permission_denied, query_too_heavy, no_data, partial_result, timeout and metric_version_break. Refines [L-MCP-119](../claire-mcp/L-MCP-119.md).

# Evidence

The catalog-and-data-discovery SKILL.md in the vendor's public Claude plugin repo (commit of 2026-09-15), read 2026-11-19; the vendor reports the external_id behaviour from live runs; not probed here[^evidence]

[^evidence]: Field evidence
