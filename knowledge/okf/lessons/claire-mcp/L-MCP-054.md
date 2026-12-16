---
type: "IDMC Lesson"
title: "CLAIRE GPT is nondeterministic: rehearse, and pin the good conversations"
description: "The same CLAIRE GPT prompt passed, asked 'which asset?', or drifted into a DQ-rule plan on different runs."
tags: ["claire-mcp", "law"]
x-idmc-id: "L-MCP-054"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT is nondeterministic: rehearse, and pin the good conversations

The same CLAIRE GPT prompt passed, asked 'which asset?', or drifted into a DQ-rule plan on different runs. Phrase questions with explicit anchors ('the business term X', the platform and the object type, and 'in the `<dataset>` dataset' for catalog and DQ-score questions only: in a 'Query the data' prompt the dataset name is searched as an asset and can switch the answer to a same-named view, [L-MCP-122](../claire-mcp/L-MCP-122.md)), start a new conversation for every prompt, run each prompt about 30 minutes before use and pin the good conversations as fallbacks, and do not rescan catalog sources shortly before.

# Evidence

Different answers across runs of one prompt; 70 recorded runs; a final 8-prompt set passed 7/8 the first time; a dataset-pinned 'Query the data' count passed 1 of 2 (2026-10-01)[^evidence]

[^evidence]: Field evidence
