---
type: "IDMC Lesson"
title: "Make CLAIRE GPT answer business questions from the glossary"
description: "Create a glossary domain whose description states what the company does and its goal; add a term for every business concept (and one that explains legacy technical names); link each term to its physical assets; write cu…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-072"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make CLAIRE GPT answer business questions from the glossary

Create a glossary domain whose description states what the company does and its goal; add a term for every business concept (and one that explains legacy technical names); link each term to its physical assets; write curated descriptions on catalog sources, databases and schemas; and set descriptions in the source system too, so rescans keep them. Script it idempotently with undo files, then test with a fixed question set phrased as "the business term X". Prompt rules are in the CLAIRE folder.

# Evidence

18 of 18 test questions answered correctly[^evidence]

[^evidence]: Field evidence
