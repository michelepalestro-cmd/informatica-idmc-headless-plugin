---
name: idmc-mdm
description: "Use for Informatica IDMC MDM SaaS / Business 360: model business entities, match and merge rules, ingest, search, export and clean up records, golden records, and mastering a table end to end. Also for a single customer view, de-duplicating customers or other entities, and customer ids across systems."
---

# IDMC co-pilot: Master data management (MDM SaaS, Business 360)

Part of the **informatica-idmc-headless** plugin (the IDMC co-pilot). Paths are relative to the plugin root, `${CLAUDE_PLUGIN_ROOT}`
(two folders above this skill's folder). Use `python3` (on Windows `python` or `py`).

## Ground rules (from the core `informatica-idmc-headless` skill; they always apply)
- **Lessons first (OKF).** Before any call or design choice, look the step or error up in the lesson bundle:
  `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" search "<thing or error>" --domain mdm`
  (drop `--domain` to search every area). Hits are lessons (`L-...`) and guides, cheat sheets and blueprints (`G:...`); open the best hit with `okf.py get <id>`. Each hit shows its trust tier
  (unverified / machine-confirmed / human-reviewed) and freshness: prefer fresh, current lessons; a STALE one is a lead,
  not a fact, so re-probe it in this org and record the proof with `okf.py verify <id> --evidence "<what you saw>"`.
  The search also covers the user's own lessons (`~/.idmc_toolkit/okf-local/`, and older `lessons-local.jsonl`).
  Then the area's `knowledge/10-mdm/lessons.md`.
- **Prove the org first.** `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/check_login.py"` (one login attempt per run: retries
  lock the account). Take every host from `products[].baseApiUrl`; never hand-build a pod URL.
- **The user's systems are the right systems.** Never steer to another technology; ask if none is named.
- **Never say "not possible"** before the workaround ladder in
  `knowledge/00-start-here/08-new-pipeline-milestones-any-source-any-target.md` is worked in this org.
- **Writes are dry runs** until the org guard passes (`--execute --expect-org <orgIdV3>`); say what will change first.
- **Evidence, not claims:** finish with ids, row counts, job states or the API answer that proves the result
  (`knowledge/14-working-with-claude/02-evidence-discipline.md`).

## What users ask for
- Master a table into golden records.
- Load, search and export MDM records headless.
- Tune match and merge.
- Set up MDM for their own kind of record, end to end, and load millions.

## How to work
1. Know which plane does what (doc 01: runtime vs design).
2. Model and match-merge (doc 03); follow the repeatable playbook for the dataset type (doc 05).
3. New domain or bulk load: follow doc 06 step by step. First write down every field, record type and existing rule; test
   on marked copies; ask the owner before the real load.
4. Ingest, search, export and clean up records (doc 02); prove counts before and after merge.

## Read (in this order when unsure)
| Need | File |
|---|---|
| **Start here:** the cheat sheet (what works, what doesn't, fastest path, traps) | `knowledge/10-mdm/README.md` |
| Runtime vs design | `knowledge/10-mdm/01-mdm-saas-runtime-vs-design.md` |
| Records: ingest, search, export, cleanup | `knowledge/10-mdm/02-mdm-records-ingest-search-export-cleanup.md` |
| Business 360 modeling and match-merge | `knowledge/10-mdm/03-business-360-modeling-match-merge.md` |
| P360 vs MDM SaaS, licensing | `knowledge/10-mdm/04-p360-vs-mdm-saas-licensing-notes.md` |
| **Set up MDM headless, end to end; bulk load** | `knowledge/10-mdm/06-set-up-mdm-headless-end-to-end.md` |
| Mastering a table: repeatable playbook | `knowledge/10-mdm/05-mastering-a-table-repeatable-playbook.md` |
| Coming from SQL or Python (skill `idmc-sql-python`) | `knowledge/10-mdm/07-from-sql-and-python-to-cdi-and-mdm.md` |

## Tools (`--help` on each)
- `toolkit/lib/idmc_mdm.py`: read and save model objects, list the entities behind a taskflow, start a job, follow its
  steps and counts. Writes are dry runs until `--execute --expect-org <orgIdV3>`.
- Record search, ingest and delete are hand-built calls: host `Session().hosts()["mdm"]` and headers as in
  `knowledge/10-mdm/02-mdm-records-ingest-search-export-cleanup.md`, gated with `idmc_http.WriteGate`.
- MCP tools, when `/informatica-idmc-headless:connect-mcp` has connected the org's servers (`mcp__plugin_informatica-idmc-headless_idmc__*`): `cust_*` (fuzzy customer
  search, golden record, related records; needs MDM)
- No MDM licence: `toolkit/demos/customer_master_csv/` (clean, deduplicate, customer ids with plain CDI mappings)

## When you learn something
Save it as a generic OKF lesson (no org ids, hosts, people or secrets) on this machine:
`python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" save --domain mdm --kind GOTCHA --title "..." --text "..." --evidence "..."`,
or run `/informatica-idmc-headless:save-lesson`. It lands in `~/.idmc_toolkit/okf-local/`; never write inside the plugin folder.
