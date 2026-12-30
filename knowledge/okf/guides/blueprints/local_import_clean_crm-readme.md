---
type: "IDMC Blueprint"
title: "Local import-and-clean play: a CRM file on your computer -> IDMC -> Salesforce"
description: "Start at BUILD.md. The Control Tower and the OKF lesson bundle are in tools/okf_tower/."
tags: ["blueprint"]
x-idmc-id: "G:blueprints/local_import_clean_crm-readme"
x-idmc-source: "toolkit/demos/local_import_clean_crm/README.md"
generated: {"by": "idmc-mp/kb"}
sources: [{"id": "source", "resource": "toolkit/demos/local_import_clean_crm/README.md", "title": "Source document (edit this, then rebuild)"}]
---

# Local import-and-clean play: a CRM file on your computer -> IDMC -> Salesforce

**What it shows.** A person exports contacts from Salesforce to a spreadsheet, edits it the way people do (capitals,
stray spaces, five phone formats, state codes, `USA`, a pasted duplicate, real promotions, new contacts, a couple of
broken rows) and wants it back in the CRM, clean. IDMC does the cleaning; nothing goes through a warehouse. The
Control Tower narrates every step live, with the lesson behind it and its proof.

```
 this computer                                         IDMC (cloud)                 Salesforce
 ┌──────────────────────────────────────────┐          ┌──────────────────────┐     ┌──────────┐
 │ ~/idmc-local/crm/                        │          │ project Local Import │     │ Contact  │
 │   lic_contacts_export.csv  <───┐         │  design, │ Clean / CRM Play     │     │          │
 │   lic_contacts_edited.csv  ──┐ │         │  orches- │  m_lic_10_export     │     │          │
 │   lic_rejects.csv        <─┐ │ │         │  tration │  m_lic_20_import     │     │          │
 │   lic_contacts_after.csv <┐│ │ │         │ <──────> │  m_lic_30_readback   │     │          │
 │                           ││ │ │         │          └──────────────────────┘     │          │
 │ Secure Agent (this PC) ───┴┴─┴─┴── reads/writes files, calls Salesforce API ───> │          │
 │ Control Tower http://127.0.0.1:8765  (what the agent does, and why)              └──────────┘
 └──────────────────────────────────────────┘
```

| Step | IDMC | What it proves |
|---|---|---|
| 1 Export | `mt_lic_10_export`: Salesforce Contact -> `lic_contacts_export.csv` | the agent on this PC reaches Salesforce and writes a local file |
| 2 Edit | scripted edits (or `--edit excel`: you edit it yourself) | real-world mess, reproducible |
| 3 Predict | `lic_rules.py` (rules C01-C08, the same table the mapping was generated from) | an acceptance test written before the run |
| 4 Import | `mt_lic_20_import`: file -> Expression (C01-C08) -> Sorter + previous-row dedupe -> Router: UPDATE on Id / INSERT / reject file | IDMC cleans, matches and loads; broken rows never reach the CRM |
| 5 Read back | `mt_lic_30_readback` -> `lic_contacts_after.csv`, compared value by value | the CRM is the proof, not the job status |

**IDMC services:** Data Integration (mappings, mapping tasks), a Secure Agent on the user's computer, CSVFile and
Salesforce connections. **Stand-ins:** none; the edits in step 2 are scripted so a rehearsal is reproducible.
**Cost:** 3 jobs per play (4 with the optional seed), a few dozen Salesforce API calls, and a few KB of Salesforce
storage for new contacts. **Rebuild time:** about 15 minutes after the agent is installed.

**Status: ADAPTED.** Every pattern is PROVEN in an earlier form (flat-file source and target, Salesforce targets,
the cleanse/dedupe/router shape of `core/mapgen/examples/retail/m_ex_customer_cleanse.json`); this combination on a
local Windows agent is new. BUILD.md records what each run showed.

Start at [BUILD.md](../../../../toolkit/demos/local_import_clean_crm/BUILD.md). The Control Tower and the OKF lesson bundle are in `tools/okf_tower/`.
