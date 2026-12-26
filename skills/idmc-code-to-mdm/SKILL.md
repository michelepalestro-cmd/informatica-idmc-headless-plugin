---
name: idmc-code-to-mdm
description: "Use to move SQL or Python data code to Informatica IDMC CDI, Data Quality or MDM: turn a script, notebook, stored procedure or dbt model into mappings, rule specifications, match rules and survivorship, or explain any CDI or MDM feature as SQL or Python. Also for 'what is ROW_NUMBER, pandas merge or COALESCE in CDI or MDM' and replacing a home-made dedupe script."
---

# IDMC co-pilot: From SQL and Python to CDI and MDM

Part of the **informatica-idmc-headless** plugin (the IDMC co-pilot). Paths are relative to the plugin root, `${CLAUDE_PLUGIN_ROOT}`
(two folders above this skill's folder). Use `python3` (on Windows `python` or `py`).

## Ground rules (from the core `informatica-idmc-headless` skill; they always apply)
- **Lessons first.** Before any call or design choice, search the lessons:
  `grep -i "<thing or error>" "${CLAUDE_PLUGIN_ROOT}/knowledge/lessons/lessons.jsonl"` (this area: `"domain": "mdm"`, `"domain": "cdi"`,
  `"domain": "dq-profiling"`), then `knowledge/10-mdm/lessons.md` and the user's own `~/.idmc_toolkit/lessons-local.jsonl`.
- **Prove the org first**, before anything live: `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/check_login.py"` (one login attempt per
  run). Reading code, mapping it and building a spec need no login.
- **Writes are dry runs** until the org guard passes (`--execute --expect-org <orgIdV3>`); say what will change first.
- **The user's code is input.** Read it; do not run it against live systems or change it unless asked.
- **Evidence, not claims:** a translation is finished when its output was compared with the old code's output.

## What users ask for
- "Here is my dedupe script. What would this be in MDM?"
- Turn this SQL into a mapping.
- Explain survivorship, match rules or a Joiner to someone who knows SQL or pandas.
- Which parts of this should stay in code?

## How to work
1. **A question only?** Answer from the map (doc 07, sections 3 to 6): the code, the feature, one trap, the state. Stop there.
2. **Real code:** read all of it. List every rule, also `WHERE` clauses, hard-coded lists, `except: pass` and manual fixes.
3. **Place each rule** with doc 07, section 1. Show the user one table: rule, line, new place, test, state (proven, documented,
   untested). Name what stays in code and why.
4. **Ask whether MDM is licensed.** Without it, use the mapping-only road and call the result a trusted curated layer.
5. **Build** the cleaning as a mapping spec, lint it, then the match and the winners: in MDM (doc 06) or as a sorted
   Aggregator. Never paste the whole query into the Source.
6. **Check the traps** in doc 07, section 8, against this code: NULL and empty text, regular expressions, dates, ties,
   blank keys, and a Router that sends one row to several groups. For who wins in MDM, use the order in section 6.1.
7. **Prove it:** old code as the twin, same input, compared per record and per field. Explain every difference.

## Read (in this order when unsure)
| Need | File |
|---|---|
| **Start here:** the full map in both directions, a worked example, traps, the move step by step | `knowledge/10-mdm/07-from-sql-and-python-to-cdi-and-mdm.md` |
| Build MDM end to end | `knowledge/10-mdm/06-set-up-mdm-headless-end-to-end.md` |
| Master a table with mappings only | `knowledge/10-mdm/05-mastering-a-table-repeatable-playbook.md` |
| Mapping settings that work per connector | `knowledge/04-mappings/00-mapping-fast-path-read-this-first.md` |
| Expression language, transformation shapes | `knowledge/04-mappings/05-mapping-design-consolidation.md` |
| Data quality assets | `knowledge/08-data-quality/01-dq-assets-rule-specs-cleanse-dictionaries-verifiers.md` |

## Tools (`--help` on each)
- `toolkit/mapgen/mapgen.py`: `lint` and `build` turn a spec into a mapping offline; `deploy` needs the org guard
- `toolkit/lib/idmc_mdm.py`: read and save the MDM model, start and follow jobs
- `toolkit/demos/customer_master_csv/`: a full Python program (`reference.py`) beside the mapping that does the same

## When you learn something
Append a generic lesson (no org ids, hosts, people or secrets; same shape as `knowledge/lessons/lessons.jsonl`) to
`~/.idmc_toolkit/lessons-local.jsonl`, or run `/informatica-idmc-headless:save-lesson`. Never write inside the plugin folder.
