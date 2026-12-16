---
type: "IDMC Lesson"
title: "A Data Access Service Connector would not publish in one org: an empty 'Publish Error' from the designer and from asset/v1/publish"
description: "In one org every publish of a Data Access Service Connector ended in item state ERROR 'Publish Error' with no message: the designer's call `.../activevos-central/<org>/app/florence-design/services/JSON/cpfPublish` answe…"
tags: ["cai", "wall", "500", "HTTP 500"]
x-idmc-id: "L-CAI-139"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Data Access Service Connector would not publish in one org: an empty 'Publish Error' from the designer and from asset/v1/publish

In one org every publish of a Data Access Service Connector ended in item state ERROR 'Publish Error' with no message: the designer's call `.../activevos-central/<org>/app/florence-design/services/JSON/cpfPublish` answered HTTP 500 `{"publishErrorResponse":{"errorTitle":"Publish Error","errorMessage":{}}}` and the REST job `asset/v1/publish` gave the same item state. It failed for a connector with no action, with a SELECT, with a stored-procedure call and with test values set; neither Secure Agent's process engine logged a request, so the cloud rejected it before any agent was involved, and a REST service connector published minutes later in the same org. Check that a Data Access Service Connector publishes in the target org before designing on it; the routes around it are the database's own REST layer ([L-CAI-146](../cai/L-CAI-146.md)) or a JDBC app connection on an agent whose runtime has that connector, and the cpfPublish 500 is the signature for a vendor case.

# Evidence

4 headless variants and 1 designer publish, all ERROR; a REST service connector published SUCCESS in the same org; no agent access-log line in the window (2026-10-08)[^evidence]

[^evidence]: Field evidence
