---
type: "IDMC Lesson"
title: "Set a connection secret encrypted without the UI: author it encrypted with an empty value, then PUT asset/v1/update on the -cai host"
description: "Author the secret attribute in the AI_CONNECTION XML as `encrypted=\"true\"` with an empty value and import it."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-132"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Set a connection secret encrypted without the UI: author it encrypted with an empty value, then PUT asset/v1/update on the -cai host

Author the secret attribute in the AI_CONNECTION XML as `encrypted="true"` with an empty value and import it. Then `PUT https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/update?assetType=AppConnection` (header `INFA-SESSION-ID`, JSON) with `{"connections":[{"guid":{"$t":"<objectId>"},"attributes":[{"key":{"$t":"Password"},"value":{"$t":"<secret>"}}]}]}` returns `{"status":{"$t":"SUCCESS"}}`. Republish the connection, then its dependent processes ([L-CAI-133](../cai/L-CAI-133.md)). The export then carries `encrypted="true"` with an empty value and the runtime authenticated; a wrong value set the same way was refused by the broker. If the attribute was authored `encrypted="false"`, the same call stores, and exports, the value in plaintext. This proves [L-CAI-015](../cai/L-CAI-015.md) for app connections and settles the open point of [L-CAI-060](../cai/L-CAI-060.md) and [L-CAI-061](../cai/L-CAI-061.md).

# Evidence

plaintext in the export before; after the route no plaintext and the connection authenticated; a wrong value refused 'Client failed to authenticate using SASL: PLAIN' (2026-10-08)[^evidence]

[^evidence]: Field evidence
