---
type: "IDMC Lesson"
title: "MDM Search API: sort and typed filters, MODEL_VERSION header, IDS-SESSION-ID alone, and search plus fields rejected together"
description: "`POST https://<pod>-mdm.<domain>.informaticacloud.com/search/public/api/v1/search` with `IDS-SESSION-ID: <v3 sessionId>` only (no JWT) and the body `{\"entityType\":\"<be>\",\"search\":\"*\",\"pageSize\":500,\"pageOffset\":0,\"recor…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-091"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM Search API: sort and typed filters, MODEL_VERSION header, IDS-SESSION-ID alone, and search plus fields rejected together

`POST https://<pod>-mdm.<domain>.informaticacloud.com/search/public/api/v1/search` with `IDS-SESSION-ID: <v3 sessionId>` only (no JWT) and the body `{"entityType":"<be>","search":"*","pageSize":500,"pageOffset":0,"recordOffset":<n>,"recordsToReturn":500,"sort":[{"fieldName":"<f>","order":"ASCENDING"}],"filters":{...}}`. Filter comparators: EQUALS, NOT_EQUALS, IN, BETWEEN, GREATER_THAN(_EQUAL_TO), LESS_THAN(_EQUAL_TO), STARTS_WITH, CONTAINS, IS_MISSING, IS_NOT_MISSING (the last two need a reindex job first). A request that sets both `search` and `fields` is rejected. Send `MODEL_VERSION: <epoch ms>` so a just-changed model is not served from the 5-minute metadata cache. At most 10,000 records per query, and a search string longer than 4,000 characters can fail. Refines [L-MDM-025](../mdm/L-MDM-025.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
