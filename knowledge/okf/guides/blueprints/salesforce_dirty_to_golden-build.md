---
type: "IDMC Blueprint"
title: "Rebuild: Salesforce dirty-to-golden"
description: "Copy config.example.json to config.json and idmc/profile.example.json to idmc/profile.json, fill both in, then work down the steps. Every write is a dry run until --execute --expect-org <orgIdV3>. The numbers match the 30-step walkthrough people are shown, so a presenter can point at the same step.…"
tags: ["cdi", "claire-mcp", "agent", "blueprint"]
x-idmc-id: "G:blueprints/salesforce_dirty_to_golden-build"
x-idmc-source: "toolkit/demos/salesforce_dirty_to_golden/BUILD.md"
generated: {"by": "idmc-mp/kb"}
sources: [{"id": "source", "resource": "toolkit/demos/salesforce_dirty_to_golden/BUILD.md", "title": "Source document (edit this, then rebuild)"}]
---

# Rebuild: Salesforce dirty-to-golden

Copy `config.example.json` to `config.json` and `idmc/profile.example.json` to `idmc/profile.json`, fill both in, then
work down the steps. Every write is a dry run until `--execute --expect-org <orgIdV3>`. The numbers match the 30-step
walkthrough people are shown, so a presenter can point at the same step. **Channel** says what each step really uses:
`MCP` (a managed MCP server tool), `REST` (an IDMC API), `SF` (the Salesforce API, not IDMC) or `Manual`.

## Setup (one time)
| # | Step | Channel | Command / call | Verify |
|---|---|---|---|---|
| 1 | Connect Claude to IDMC | REST | `python toolkit/check_login.py` (one login per run) | org name + orgIdV3 printed |
| 2 | Install the Secure Agent | Manual | installer + install token (L-AGENT-001) | agent appears in Administrator |
| 3 | Enable Data Integration + Data Quality on the agent | REST | runtime service selections (`knowledge/02-secure-agent`) | services `RUNNING` |
| 4 | Check the agent | MCP | `troubleshooting.ts_get_agent_health_summary` | agent active |
| 5 | Find the runtime environment | MCP | `connectionmanagement.list_connection_runtime_environments` | your group listed |
| 6 | Salesforce connection | MCP / REST | `get_connection_by_name` (MCP also has `create_connection`) | id returned |
| 7 | Test it from the agent | MCP | `test_connection_by_id` | "The test for this connection was successful." |

## Discover
| # | Step | Channel | Command / call | Verify |
|---|---|---|---|---|
| 8 | Prove the org before any write | REST | every script: `--expect-org` | mismatch stops the script |
| 9 | Salesforce objects and fields | MCP | `get_objects`, `get_object_metadata {id, objectName}` | Contact fields with types |
| 10 | Measure the dirty data | SF | read-only SOQL `COUNT` / `GROUP BY` (profiling over MCP answers Unknown tool, L-MCP-164) | before-counts saved |
| 11 | Add the custom fields (below) + edit access for the integration user | SF | metadata deploy | fields visible to the user |
| 12 | Confirm IDMC sees them | MCP | `get_object_metadata` | `Is_Golden__c` is boolean: map it as a checkbox |
| 13 | Catalog Salesforce | REST | catalog source + scan (`knowledge/09-catalog-lineage`) | objects and fields in search |
| 14 | Project + step folders | REST | `python idmc/sfg_folders.py folders --execute --expect-org <id>` | 6 folders; ids written to `idmc/profile.json` |

Custom fields. **Account:** `Company_Code__c` (external id, used by the data load), `Account_Key__c`, `Account_Domain__c`,
`Golden_Account_Id__c`, `Is_Golden_Account__c`, `Account_Dup_Count__c`, `Deal_Count__c`, `Open_Pipeline__c`, `Won_Amount__c`,
`Lost_Amount__c`, `Contact_Count__c`, `Last_Enriched__c`. **Contact:** `Person_Key__c`, `Golden_Contact_Id__c`, `Is_Golden__c`
(checkbox), `Duplicate_Count__c`, `DQ_Score__c`, `DQ_Status__c`, `DQ_Fixes__c`, `Title_Std__c`, `Master_Account_Id__c`,
`Link_Status__c`. **Opportunity:** `Deal_DQ_Status__c`, `Deal_Issues__c`, `Close_Date_Past__c`. The integration user also
needs edit on `Opportunity.AccountId`, or every re-linked deal fails.

## Build the 4 steps (headless CDI with the generator, `toolkit/mapgen`)
DQ assets first, because mapping 3 references them. Clone them in folder `5 - DQ rules and cleanse` (no API creates a rule spec from scratch: clone
one from your org, L-DQ-010; `toolkit/demos/local_import_clean_crm/idmc/lic_dq.py` is a working cloner to adapt), named:
`SFG - Email format valid`, `SFG - Phone format valid` (10 digits US, 11 starting with 1, or +country), `SFG - US state valid`
(2-letter code or full name; applied only to US or blank countries), `SFG - Required value present`, and the cleanse
`SFG - Standardize text for matching` (trim, collapse spaces, upper case). Put their v3 ids in `idmc/profile.json` `vars`.

| # | Step | Channel | Command | Verify |
|---|---|---|---|---|
| 15 | Step 1: Account master | REST | `python toolkit/mapgen/mapgen.py --profile idmc/profile.json deploy idmc/specs/m_sfg_1_account_master.json` | lint 0; task created |
| 16 | Step 2: Re-link | REST | same, `m_sfg_2_relink.json` | lint 0 |
| 17 | Find the DQ assets | MCP | `dataqualityassets.search_assets {type, limit}` | 4 rules + cleanse |
| 18 | Step 3: Contact DQ + golden contacts | REST | same, `m_sfg_3_contact_dq.json` | lint 0 |
| 19 | Read the design back | MCP | `troubleshooting.ts_get_mapping_details_by_name` | your description + transformations |
| 20 | Run step 3 alone | MCP | `jobmanagement.run_mapping_task`, then `get_job_status` | rows written, 0 failed |
| 21 | If it fails | MCP | `ts_get_activity_session_log` | the field error (first run here: checkbox precision) |
| 22 | Step 4: Account rollup | REST | same, `m_sfg_4_account_rollup.json` | lint 0 |
| 23 | Run the rollup | MCP | `run_linear_taskflow` (step 4 of the flow) | every Account has deal totals |

`mapgen deploy` without `--execute` is a dry run (it prints the plan). Each spec names its own folder through
`${FOLDER_n_GUID}` (L-CDI-333).

## Governance (CDGC)
| # | Step | Channel | Command / call | Verify |
|---|---|---|---|---|
| 24 | Field lineage | REST | IICS catalog source + scan, stitched to the Salesforce source with MERGE (`get_asset_lineage` over MCP answers Unknown tool, L-MCP-153) | Contact.Email -> DQ -> Contact.DQ_Score__c |
| 25 | Glossary | REST | data360 glossary create (MCP `create_asset` answers Unknown tool) | terms in search |
| 26 | Link terms to fields | MCP | `cdgccatalogenrichment.edit_data_asset_business_glossaries` | term on the field |
| 27 | Read a field's term and score | MCP | `cdgccatalogdiscovery.get_asset_details`, `cdgcdataqualityscore.get_asset_score` | term + score |

## Operate
| # | Step | Channel | Command / call | Verify |
|---|---|---|---|---|
| 28 | Taskflow (+ optional schedule) | REST | `POST /api/v2/workflow` with the 4 tasks in order, `stopOnError` true (L-CDI-069); schedule `POST /api/v2/schedule` (L-CDI-073) | task ids in order |
| — | Tidy | REST | `python idmc/sfg_folders.py tidy --execute --expect-org <id>` | each mapping next to its task, one description |
| 29 | Run the flow | MCP | `jobmanagement.run_linear_taskflow`, poll `get_job_status` | 4 steps, rows written, 0 failed; a second start while one runs = `REPO_17315` |
| 30 | Schedule state | MCP + REST | `ts_get_schedule_details`, then the taskflow's `scheduleId` | **enabled is not bound** (L-CDI-334); bind only on the owner's word (L-CDI-075) |

Before every showing: `python verify/verify_mcp_claims.py` (read-only). It must end "all as expected".

## Gotchas
- `Is_Golden__c` is a checkbox: as an integer field the first run failed with an invalid precision; read the session log over MCP (step 21).
- Match keys: ignore LLC / Inc / The and bracket text; `REG_REPLACE` with `$1` back-references broke a run, so avoid them.
- Survivorship should keep the existing golden record, or a second batch changes golden ids.
- Salesforce lower-cases e-mail on save: do not claim IDMC did it.
- Salesforce state picklists reject codes on load: load full state names.
- Moving assets later? Use FRS MoveEntities and re-point the generator profile (L-CDI-332, L-CDI-333).
- Catalog lineage crawls: 4 threads, retries, count failures (L-CDGC-279).

## UI-only walls
None in the build path. Installing the Secure Agent needs a shell or the installer on the host.

## Teardown
Delete the taskflow, tasks and mappings (unbind any schedule first, L-CDI-053), the DQ assets, then the folders
(`DELETE /frs/v1/Folders('<id>')`, L-MIG-133) and the project. Delete only demo rows in Salesforce; back them up first.

# Lessons cited

* [L-AGENT-001](../../lessons/agent/L-AGENT-001.md)
* [L-CDGC-279](../../lessons/cdgc/L-CDGC-279.md)
* [L-CDI-053](../../lessons/cdi/L-CDI-053.md)
* [L-CDI-069](../../lessons/cdi/L-CDI-069.md)
* [L-CDI-073](../../lessons/cdi/L-CDI-073.md)
* [L-CDI-075](../../lessons/cdi/L-CDI-075.md)
* [L-CDI-332](../../lessons/cdi/L-CDI-332.md)
* [L-CDI-333](../../lessons/cdi/L-CDI-333.md)
* [L-CDI-334](../../lessons/cdi/L-CDI-334.md)
* [L-DQ-010](../../lessons/dq-profiling/L-DQ-010.md)
* [L-MCP-153](../../lessons/claire-mcp/L-MCP-153.md)
* [L-MCP-164](../../lessons/claire-mcp/L-MCP-164.md)
* [L-MIG-133](../../lessons/migration/L-MIG-133.md)
