---
type: "IDMC Lesson"
title: "Real-time Salesforce writes: OAuth client credentials through a CAI REST connector, now on an External Client App"
description: "The built-in CAI Salesforce connector needs the ModifyMetadata permission, which breaks least privilege for an integration user."
tags: ["connections", "decision", "401"]
x-idmc-id: "L-CONN-063"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Real-time Salesforce writes: OAuth client credentials through a CAI REST connector, now on an External Client App

The built-in CAI Salesforce connector needs the ModifyMetadata permission, which breaks least privilege for an integration user. For real-time writes, build your own CAI REST service connector that obtains a token with OAuth client credentials from a Connected App (token parameters sent as a form-encoded body, not in the URL) and upserts idempotently with `PATCH /services/data/v<nn>/sobjects/<Object>/<ExternalIdField>/<value>`, linking parents through external-id relationship fields. CDI connections in these sources used user, password and token ([L-CONN-058](../connections/L-CONN-058.md)); OAuth on a CDI Salesforce connection was not tested. A newly created Salesforce Connected App could no longer be given a client-credentials Run As user (Setup > Edit Policies answered 'Invalid User' for every user, and the Metadata API silently dropped `oauthClientCredentialUser`); older apps keep the Run As they got at creation. Create an External Client App with the client-credentials flow running as the integration user instead, read its secret once (it is shown once), point the CAI REST connection at it by re-importing the connection with OVERWRITE and republishing ([L-CAI-061](../cai/L-CAI-061.md)), prove one real call, then block the old app (its token call then returns `app_blocked`). Rotating the integration user's password: the REST `/password` resource returned NOT_FOUND while SOAP `setPassword` worked; delete the user's AuthSession records to revoke live sessions (cached sessions then get 401 INVALID_SESSION_ID); update the IDMC Salesforce connection in the same minute (the security token can stay empty when the agent's IP is trusted), and rerun any task that logged in during the swap.

# Evidence

Service connector, app connection and processes published and served (2026-09-25); all CAI logins moved to an External Client App within minutes, the old app blocked, a new record created its CRM contact in real time, and 87 integration logins after the password rotation had 0 failures (2026-10-03)[^evidence]

[^evidence]: Field evidence
