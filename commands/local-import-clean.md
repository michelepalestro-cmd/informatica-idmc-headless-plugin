---
description: "Demo: a CRM file on this PC -> local Secure Agent -> IDMC cleaning -> Salesforce, live in the Control Tower"
argument-hint: "[build|run|check]"
---

Use the informatica-idmc-headless skill. Blueprint: `${CLAUDE_PLUGIN_ROOT}/toolkit/demos/local_import_clean_crm/` (read its README.md and BUILD.md first).
The user wants: $ARGUMENTS

Everything runs on the user's computer: a Secure Agent installed here reads and writes files in a local folder and
talks to Salesforce; IDMC holds the mapping design and orchestrates. No cloud warehouse is involved.
1. Start the dashboard (`/informatica-idmc-headless:control-tower`) so the user watches each step.
2. `check`: `python "${CLAUDE_PLUGIN_ROOT}/toolkit/demos/local_import_clean_crm/idmc/lic_build.py" check` (org, local agent, connections).
   If there is no config yet, run `... lic_build.py init` and tell the user which two files to fill in.
3. `build`: dry run first, then `... lic_build.py build --execute --expect-org <orgIdV3>` after the user agrees.
4. `run`: ask first (3 jobs), then `python "${CLAUDE_PLUGIN_ROOT}/toolkit/demos/local_import_clean_crm/idmc/lic_play.py" run --execute
   --expect-org <orgIdV3>` (`--edit excel` lets the user make the edits themselves in Excel).
5. Report: rows updated, added, rejected, merged, and mismatches (must be 0), with the dashboard address.
