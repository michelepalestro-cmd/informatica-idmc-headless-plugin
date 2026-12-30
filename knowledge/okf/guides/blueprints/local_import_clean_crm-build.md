---
type: "IDMC Blueprint"
title: "Build the local import-and-clean play"
description: "All scripts are in idmc/, standard-library Python 3.10+, Windows or macOS/Linux. Writes are dry runs unless --execute --expect-org <orgIdV3> is given. Your settings live OUTSIDE the toolkit in ~/.idmc_toolkit/lic/."
tags: ["agent", "connections", "dq-profiling", "blueprint"]
x-idmc-id: "G:blueprints/local_import_clean_crm-build"
x-idmc-source: "toolkit/demos/local_import_clean_crm/BUILD.md"
generated: {"by": "idmc-mp/kb"}
sources: [{"id": "source", "resource": "toolkit/demos/local_import_clean_crm/BUILD.md", "title": "Source document (edit this, then rebuild)"}]
---

# Build the local import-and-clean play

All scripts are in `idmc/`, standard-library Python 3.10+, Windows or macOS/Linux. Writes are dry runs unless
`--execute --expect-org <orgIdV3>` is given. Your settings live OUTSIDE the toolkit in `~/.idmc_toolkit/lic/`.

## 0. The Control Tower (optional, recommended)
`python ../../okf_tower/tower.py --open` -> http://127.0.0.1:8765/#runs. Every script below writes its steps there.

## 1. Install a Secure Agent on this computer
Why: the files live on this computer, and only an agent installed here can read them (L-CONN-067).
- Installer URL and a fresh install token: `GET /api/v2/agent/installerInfo/win64` (or `mac64`/`linux64`); the token
  expires in 24 h (L-AGENT-001). Verify the installer's SHA-256 against `checksumDownloadUrl`.
- Windows: run the installer (it needs local admin), then in the Secure Agent Manager enter the IDMC user and the
  install token. macOS/Linux: L-AGENT-002 (start the daemon first, then `consoleAgentManager configureToken`).
- Verify: `python idmc/lic_build.py check` shows `runtime '<name>' ready`.

## 2. Configure
`python idmc/lic_build.py init` writes `~/.idmc_toolkit/lic/config.json` (runtime environment name, local folder,
connection names, the SOQL filter that selects the demo contacts) and `~/.idmc_toolkit/lic/salesforce.txt`
(`SF_USER`, `SF_PASS`, `SF_TOKEN`). A laptop's egress IP is rarely in the org's trusted ranges, so the security token
is needed (L-CONN-110). Salesforce: Settings > Reset My Security Token.

## 3. Build (project, folder, two connections, four mappings and tasks)
```
python idmc/lic_build.py build                                 # dry run: prints every request
python idmc/lic_build.py build --execute --expect-org <orgIdV3>
```
Verify: both connection tests return 200; four mapping tasks `mt_lic_00_seed/10_export/20_import/30_readback`.
Undo: delete the four tasks and mappings, the two connections, then the folder (export first).

## 4. Optional seed (an org with no demo contacts)
`python idmc/lic_play.py seed --execute --expect-org <orgIdV3>` loads `infra/sample_contacts.csv` (20 fictional
contacts) through the agent. Then set `contact_filter` to `Email LIKE '%@example.com'` and rebuild (step 3).

## 5. Run the play
```
python idmc/lic_play.py run --execute --expect-org <orgIdV3>              # scripted edits
python idmc/lic_play.py run --execute --expect-org <orgIdV3> --edit excel # you edit the file in Excel
```
Expected: `mismatches: 0`; the Control Tower shows the before/after table and the rejected rows.

## Gotchas
- A CSVFile connection's directory is a path on the AGENT host; the agent's OS user must read and write it (L-CONN-067).
- Salesforce State/Country picklists accept the full names only: the mapping maps codes (`TX`, `KA`) and spellings
  (`USA`, `india`) to them (rule C04/C05).
- The flat-file target overwrites its file on every run and quotes every value (Fast Path, FF row).
- The import updates on `Id`, so it never creates duplicates of exported contacts; new rows need an `AccountId`.
- Re-running the play on its own output is safe: clean values clean to themselves.

## UI-only walls
- Installing the Windows Secure Agent needs local admin rights and the installer UI (or its silent mode).

## Golden record (CDI + CDQ, written to Salesforce)

`lic_build.py build` now also runs, in this order:

1. `lic_sf_schema.py` (Metadata API `upsertMetadata`, idempotent) adds four fields to Contact: `Golden_ID__c`, `DQ_Score__c`, `DQ_Issues__c` and `Golden_Survivor__c`. It also adds the object `Golden_Contact__c`, whose `Golden_ID__c` is a unique external id, and the permission set `LIC_Golden_Record`, assigned to the login user. New fields stay invisible to the IDMC connection until that permission set is assigned.
2. `lic_dq.py` clones one rule spec and one cleanse that already exist in your org (L-DQ-010). The clones are 5 rule specs (`LIC - Email format valid`, `Phone usable`, `Last name present`, `Country is standard`, `State is a full name`) and 1 cleanse (`LIC - Standardize name for matching`).
3. `m_lic_20_import` (33 transformations) runs these steps in order:
   - CDI clean (C01-C08).
   - The cleanse asset builds the name key.
   - 5 rule specs on the raw values record what was wrong, and 5 on the clean values give the DQ score.
   - The match key is the e-mail address, or the name plus the account when there is no e-mail.
   - Survivorship: the latest row wins. The Golden ID is `G-` plus the first 10 characters of the MD5 of the match key, so it stays the same across reruns.
   - The router then writes:
     - Contact Update: clean values, Golden ID and DQ score;
     - duplicate contacts are tagged with their Golden ID, never deleted;
     - `Golden_Contact__c` Upsert on `Golden_ID__c`;
     - rejected rows go to a file on this PC.
4. `m_lic_35_golden_readback` gives the proof: `Golden_Contact__c` is read back into `lic_golden_after.csv`. The Control Tower shows it as stage 7, "Golden record".

The rehearsal dirty step (`m_lic_05`) also inserts 3 look-alike duplicates into Salesforce, so the golden record has real duplicates to merge.

# Lessons cited

* [L-AGENT-001](../../lessons/agent/L-AGENT-001.md)
* [L-AGENT-002](../../lessons/agent/L-AGENT-002.md)
* [L-CONN-067](../../lessons/connections/L-CONN-067.md)
* [L-CONN-110](../../lessons/connections/L-CONN-110.md)
* [L-DQ-010](../../lessons/dq-profiling/L-DQ-010.md)
