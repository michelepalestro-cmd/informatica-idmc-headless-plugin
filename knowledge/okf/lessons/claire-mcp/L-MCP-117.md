---
type: "IDMC Lesson"
title: "CLAIRE GPT models, regional stacks and retention (documented)"
description: "CLAIRE uses third-party LLMs deployed privately per region: Azure OpenAI in the vendor's Azure account and Anthropic Claude through Amazon Bedrock in the vendor's AWS account (a GCP-hosted catalog may use Google's agent…"
tags: ["claire-mcp", "security"]
x-idmc-id: "L-MCP-117"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT models, regional stacks and retention (documented)

CLAIRE uses third-party LLMs deployed privately per region: Azure OpenAI in the vendor's Azure account and Anthropic Claude through Amazon Bedrock in the vendor's AWS account (a GCP-hosted catalog may use Google's agent platform). US and EU have a full regional stack (models, metadata, conversation store); some regions keep only metadata and conversations locally. Prompts and responses are stored encrypted per customer, customer data in responses is not stored, and sample data shown in a conversation is gone after a refresh. Conversations go inactive after 180 days and are deleted after 13 months (2 months if CLAIRE is disabled); the UI archives conversations older than 6 months.

# Evidence

Vendor CLAIRE security, privacy and compliance white paper; CLAIRE GPT conversations documentation (July 2026)[^evidence]

[^evidence]: Field evidence
