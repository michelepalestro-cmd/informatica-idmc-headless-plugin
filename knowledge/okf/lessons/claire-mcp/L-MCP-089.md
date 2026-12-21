---
type: "IDMC Lesson"
title: "What CLAIRE GPT does, and doesn't, in an org without the data gateway service, and why it authors rather than acts"
description: "Works: generate, test and publish rules from an attached policy file (one rule per line, a reference dictionary when a rule needs one, duplicates skipped, about 7 minutes); one sentence to a published rule (L-MCP-079);…"
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-089"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What CLAIRE GPT does, and doesn't, in an org without the data gateway service, and why it authors rather than acts

Works: generate, test and publish rules from an attached policy file (one rule per line, a reference dictionary when a rule needs one, duplicates skipped, about 7 minutes); one sentence to a published rule ([L-MCP-079](../claire-mcp/L-MCP-079.md)); recommend and accept rules (named columns); clean an attached messy file (a plan, every problem with examples and generated code; 'Proceed without testing' executes it and flags what it could not fix, while its self-test and reusable mapplet need the agent's Python runtime); a trust assessment of a table from metadata, data quality scores and lineage; the unscored-tables list; explaining a mapping in business terms; an executive brief of a table; one prompt that chains find, recommend and accept. Fails: 'Query the data' ('source unsupported', [L-MCP-060](../claire-mcp/L-MCP-060.md), [L-AGENT-097](../agent/L-AGENT-097.md)); profiling or cleansing a catalog table (it needs a data preview through the gateway); creating glossary terms ('not equipped'); mapping generation ('PostgreSQL … not supported for mapping generation', [L-MCP-052](../claire-mcp/L-MCP-052.md)); finding PII columns by classification (search miss). Even with the gateway the chat authors but does not act: on an org outside the private previews it cannot write source or target data, run non-SELECT SQL, save or run a pipeline, call a CAI process or call any MCP tool (the Data Integration agent 'can't perform create, move, store, or delete operations on existing data', and drafts are saved only from the designer canvas). What it persists: rule specifications (plus any dictionaries they need) and catalog rule occurrences when recommended rules are accepted; publishing a rule does not run it ([L-MCP-079](../claire-mcp/L-MCP-079.md)). Routes that do change data, ranked: (1) CLAIRE authors the rule and your own automation detects the new RULE_SPECIFICATION (diff by id and updateTime) and executes it in a mapping or the warehouse; (2) your own agent drives the vendor-hosted MCP servers (job management runs tasks and taskflows, catalog enrichment edits glossary and classifications, the DQ agent generates and persists rules); (3) a composite MCP server that exposes CAI processes as tools to your own agents ([L-MCP-119](../claire-mcp/L-MCP-119.md); CLAIRE GPT is not a client of it); (4) CAI agent recipes with your own LLM key. Dead ends: non-SELECT SQL through 'Query the data', CLAIRE GPT calling your MCP tools, and requesting MCP tool connections for a newer org (a product decision, not an entitlement, [L-MCP-081](../claire-mcp/L-MCP-081.md)).

# Evidence

About 40 live runs in one org whose agent has no data gateway service; rule generation and publishing proven end to end on a standard org (about 4 min); 131 CLAIRE GPT and agent doc pages with no MCP or tool-call capability; route (1) designed, its execute half not built[^evidence]

[^evidence]: Field evidence
