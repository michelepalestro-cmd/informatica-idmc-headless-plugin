---
type: "IDMC Lesson"
title: "Connect Claude to IDMC with the vendor's Informatica plugin: an OAuth 2.1 public client, two connectors, then the plugin (documented)"
description: "The vendor publishes an 'Informatica' plugin for Claude Enterprise (Claude Desktop, Cowork and Claude Code)."
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-123"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connect Claude to IDMC with the vendor's Informatica plugin: an OAuth 2.1 public client, two connectors, then the plugin (documented)

The vendor publishes an 'Informatica' plugin for Claude Enterprise (Claude Desktop, Cowork and Claude Code). It bundles a 'catalog-and-data-discovery' skill (metadata-first discovery in the catalog: terms, ownership, certification, PII tags; it treats missing metadata as a gap rather than guessing) and two connectors to vendor-hosted MCP servers: Catalog Discovery (`https://mcp.<domain>.informaticacloud.com/mcp-servers/public/cdgccatalogdiscovery`) and CLAIRE Data Exploration Agent (`.../mcp-servers/public/dataexplorationagent`). Setup order: (1) in IDMC, AI Agent Engineering > Configuration > MCP Server Authorization > Informatica OAuth 2.1 > Add OAuth 2.1 Client: name it, choose Token Endpoint Authentication Method = Public, add the Claude callback URL `https://claude.ai/api/mcp/auth_callback`, select BOTH servers, Create, and copy the Client ID (a public client has no secret); (2) in Claude Desktop as the organization admin: Organization settings > Connectors > Add > 'Informatica Catalog Discovery' and 'Informatica Data Exploration', each with the pod-specific server URL and the Client ID; (3) Settings > Plugins > add the Informatica plugin, then Connect each connector: the browser redirects to the IDMC login and 'Continue Connecting' completes the per-user OAuth grant; (4) in a new conversation the plugin and its skill appear under the plugins menu. Prerequisites: a Claude Enterprise plan, an IDMC user with catalog permissions, a runtime environment with the Data Gateway (data exploration runs through it, [L-AGENT-097](../agent/L-AGENT-097.md)), and an IDMC admin to create the OAuth 2.1 client. This is the interactive, per-user counterpart of the client-credentials OAuth client used for headless machine-to-machine calls ([L-MCP-119](../claire-mcp/L-MCP-119.md)).

# Evidence

Documented: vendor walkthroughs published 2026-09-17 and 2026-09-28 (setup steps, URLs and prerequisites); the OAuth 2.1 server rollout is in the September 2026 MCP guide (L-MCP-119); not yet run end to end[^evidence]

[^evidence]: Field evidence
