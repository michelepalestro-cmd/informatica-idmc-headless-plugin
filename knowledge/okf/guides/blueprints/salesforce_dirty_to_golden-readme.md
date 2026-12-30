---
type: "IDMC Blueprint"
title: "Salesforce dirty-to-golden (CDI + CDQ + CDGC, Salesforce -> Secure Agent -> Salesforce)"
description: "A customer's messy CRM goes in; one clean customer view comes out, written back into the same Salesforce org. No warehouse, no middle store: the Secure Agent reads Salesforce, IDMC cleans, matches and rolls up, and the agent writes Salesforce back. Claude builds and runs it headless (REST + the man…"
tags: ["cdgc", "cdi", "claire-mcp", "blueprint"]
x-idmc-id: "G:blueprints/salesforce_dirty_to_golden-readme"
x-idmc-source: "toolkit/demos/salesforce_dirty_to_golden/README.md"
generated: {"by": "idmc-mp/kb", "at": "2026-12-15"}
sources: [{"id": "source", "resource": "toolkit/demos/salesforce_dirty_to_golden/README.md", "title": "Source document (edit this, then rebuild)"}]
stale_after: "2027-04-14"
---

# Salesforce dirty-to-golden (CDI + CDQ + CDGC, Salesforce -> Secure Agent -> Salesforce)

A customer's messy CRM goes in; one clean customer view comes out, written back into the same Salesforce org. No warehouse, no
middle store: the Secure Agent reads Salesforce, IDMC cleans, matches and rolls up, and the agent writes Salesforce back.
Claude builds and runs it headless (REST + the managed MCP servers); the presenter only says "upload", "run", "show".

```
 Salesforce (dirty Accounts, Contacts, Opportunities)
      |  read by the Secure Agent
      v
 tf_sfg_nightly_clean  (linear taskflow, 4 mapping tasks, stop on error)
   1  m_sfg_1_account_master   standardize company name + domain -> match key -> survivor -> golden account id, dup count
   2  m_sfg_2_relink           move Contacts + deals onto the golden company; deals with no amount -> REVIEW
   3  m_sfg_3_contact_dq       CDQ rule specs + cleanse -> DQ score/status -> match people -> golden contact id
   4  m_sfg_4_account_rollup   deal count, open pipeline, won / lost, contact count on every golden company
      |  written by the Secure Agent
      v
 Salesforce (same objects, now clean, matched and rolled up)        CDGC: catalog, field lineage, glossary on top
```

| Service | Used for |
|---|---|
| CDI | the 4 mappings and tasks, the linear taskflow |
| CDQ | 4 rule specifications + 1 cleanse, called inside mapping 3 |
| CDGC | Salesforce + IDMC catalog sources, field-level lineage, a glossary linked to the new fields |
| MCP (managed) | agent and connection checks, object metadata, running the taskflow, job status, reading designs and schedules, linking terms |

**Real vs stand-in:** everything is real (a Salesforce developer or demo org, a real Secure Agent). The dirty rows are
generated and loaded straight into Salesforce through the Salesforce API: that load is demo setup, not an IDMC step.

**Rebuild time:** about 2 hours once the agent and the Salesforce connection exist; one run of the taskflow takes about 2 minutes.

**Status:** the mapping specs and the folder layout are PROVEN in one org (2026-12-15/16); `sfg_folders.py` and
`verify/verify_mcp_claims.py` are ADAPTED (generic rewrites of the scripts that ran). Lessons: L-CDI-332..335,
L-MIG-133, L-CDGC-278..280, L-MCP-164, L-METHOD-173.

Start with `BUILD.md`.

# Lessons cited

* [L-CDGC-278](../../lessons/cdgc/L-CDGC-278.md)
* [L-CDI-332](../../lessons/cdi/L-CDI-332.md)
* [L-MCP-164](../../lessons/claire-mcp/L-MCP-164.md)
* [L-METHOD-173](../../lessons/claude-method/L-METHOD-173.md)
* [L-MIG-133](../../lessons/migration/L-MIG-133.md)
