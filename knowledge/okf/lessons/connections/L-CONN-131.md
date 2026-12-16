---
type: "IDMC Lesson"
title: "HubSpot from CDI: the native connector takes OAuth only; a REST V3 connection takes a static key as an AuthorizationCode access token, but it runs only in advanced mappings and its adapter was not deployed on the hosted runtime"
description: "The partner-built CDI 'HubSpot' connector authenticates by OAuth only (clientId, clientSecret and a refreshToken from an app install), so it cannot use a private-app or service key directly."
tags: ["connections", "gotcha", "APP_105060", "APP_13400"]
x-idmc-id: "L-CONN-131"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# HubSpot from CDI: the native connector takes OAuth only; a REST V3 connection takes a static key as an AuthorizationCode access token, but it runs only in advanced mappings and its adapter was not deployed on the hosted runtime

The partner-built CDI 'HubSpot' connector authenticates by OAuth only (clientId, clientSecret and a refreshToken from an app install), so it cannot use a private-app or service key directly. A REST V3 connection has no static-header auth, but it TESTS GREEN on a Secure Agent with authType AuthorizationCode, accessToken = the service key and tokenType Bearer. REST V3 is for advanced (elastic) mappings only: a standard mapping task using it failed with APP_13400 (that code also carries unrelated messages, [L-CDI-045](../cdi/L-CDI-045.md), so read the text). On the Informatica Cloud Hosted Agent the REST V3 adapter was not deployed (an APP_105060 adapter message, [L-CONN-018](../connections/L-CONN-018.md)), although its selections read enabled. Enabling HubSpot, REST V2 and REST V3 on a Secure Agent runtime with the selections PUT ([L-CAI-066](../cai/L-CAI-066.md)) made the adapters live about 4 minutes later. For standard mappings, use the native connector with an OAuth app, bound to that Secure Agent.

# Evidence

REST V3 connection with a Bearer service key tested 200 on a Secure Agent, APP_105060 on the hosted runtime, and the adapter live about 4 minutes after the selections PUT, all on 2026-10-28; APP_13400 with a standard mapping (2026-10-29)[^evidence]

[^evidence]: Field evidence
