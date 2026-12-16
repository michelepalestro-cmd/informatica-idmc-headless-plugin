---
type: "IDMC Lesson"
title: "The native Oracle connector needs no runtime-environment selections change and no engine restart: the planned 'connector enablement' window was not needed"
description: "The build plan assumed that adding Oracle meant enabling a connector on the shared Secure Agent, which would briefly restart its engines, so the Oracle stage was held back until other lanes finished verifying."
tags: ["connections", "overturned"]
x-idmc-id: "L-CONN-139"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The native Oracle connector needs no runtime-environment selections change and no engine restart: the planned 'connector enablement' window was not needed

The build plan assumed that adding Oracle meant enabling a connector on the shared Secure Agent, which would briefly restart its engines, so the Oracle stage was held back until other lanes finished verifying. In fact the native Oracle connector was already part of the agent's Data Integration service: the connection was created and its test answered success with no selections PUT and no restart. Check the agent's installed connectors, or simply create and test the connection, before you schedule a disruptive enablement window. Third-party JDBC drivers are different ([L-CONN-049](../connections/L-CONN-049.md), [L-CONN-051](../connections/L-CONN-051.md)).

# Evidence

GET /api/v2/connection/test/<id> -> 200 'The test for this connection was successful.' in 1.3 s, no selections PUT, no restart (2026-10-08); the stage had been delayed waiting for an enablement window[^evidence]

[^evidence]: Field evidence
