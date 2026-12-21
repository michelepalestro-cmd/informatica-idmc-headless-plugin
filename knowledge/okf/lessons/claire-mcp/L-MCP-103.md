---
type: "IDMC Lesson"
title: "Discovery without a table name is weak, and named-table search flakes about 1 in 6: re-ask in a new conversation"
description: "Questions such as 'Where can I find customer loyalty data?' or 'Which tables contain tier data?' mostly answer 'no relevant information', even when glossary terms link the tables; 'Which customers are at risk of churnin…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-103"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Discovery without a table name is weak, and named-table search flakes about 1 in 6: re-ask in a new conversation

Questions such as 'Where can I find customer loyalty data?' or 'Which tables contain tier data?' mostly answer 'no relevant information', even when glossary terms link the tables; 'Which customers are at risk of churning?' lists relevant assets and asks which one to use. Name the asset and its type ('the BigQuery view V'). Even then, about one named search in six returns a generic list of 25 assets and 'X is not found in the limited set of 25 results', and the same prompt passes on the next run; misses grew while several testers ran in parallel. Re-ask the same prompt in a New Conversation, and in a chain re-name the asset in the follow-up so CLAIRE re-discovers it. A name shared by a table and a view triggers 'table or view?': answer 'The Table' or 'The View'.

# Evidence

Business-language discovery 1 of 7; about 10 table-search misses in about 60 discovery calls[^evidence]

[^evidence]: Field evidence
