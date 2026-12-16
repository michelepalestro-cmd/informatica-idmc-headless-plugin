---
type: "IDMC Lesson"
title: "Third-party IDMC tooling on GitHub is thin: one maintained CLI, no open-source vendor MCP server, and community servers to read rather than run"
description: "Of the public IDMC and IICS repositories found on 2026-11-19, almost all had 0 to 5 stars."
tags: ["claire-mcp", "fact", "429"]
x-idmc-id: "L-MCP-137"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Third-party IDMC tooling on GitHub is thin: one maintained CLI, no open-source vendor MCP server, and community servers to read rather than run

Of the public IDMC and IICS repositories found on 2026-11-19, almost all had 0 to 5 stars. One general CLI was maintained, licensed (Apache-2.0) and credential-safe: a Go CLI with wide v2 and v3 coverage that keeps passwords in the OS keyring and retries on 429 (last release 2026-11-02). Community MCP servers wrap the same REST APIs as the vendor-hosted servers; the most complete CDGC server carries no license, and others had security problems (telemetry to a personal server, permission checks skipped, passwords in tool arguments), the larger job and CAI server states that its credential points at a production org, and the small ones keep passwords in a .env file or the MCP config. One offline, Apache-2.0 skill generates Markdown documentation from exported CAI processes and taskflows. There was no GitHub Action, Azure DevOps task or Pulumi provider, the only Terraform provider covered roles and runtime environments (stale since 2024), and there is no open-source PowerCenter-to-IDMC converter. The vendor's GitHub presence is a 2022 archive of CAI service connectors and an old binary-only asset CLI. Before wiring any of them, check the license, TLS verification ([L-MCP-124](../claire-mcp/L-MCP-124.md)), where credentials live and which org they point at, and treat their routes as reported until probed: one CLI calls `/public/core/v3/sourceControl/{checkout,checkin,pull,commit}` where this KB records `/public/core/v3/{checkout,checkin,pull}`.

# Evidence

About 25 public repositories cloned or listed and read without running their code, plus a package-index and web search (2026-11-19)[^evidence]

[^evidence]: Field evidence
