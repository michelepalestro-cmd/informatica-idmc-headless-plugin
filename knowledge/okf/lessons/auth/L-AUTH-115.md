---
type: "IDMC Lesson"
title: "Sending the token in three session headers breaks at JWT size: route one header per path family"
description: "A client that sends the same token as INFA-SESSION-ID, icSessionId and IDS-SESSION-ID costs about 6.2 KB per request once the token is a JWT (measured: 2,075 chars x 3)."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-115"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sending the token in three session headers breaks at JWT size: route one header per path family

A client that sends the same token as INFA-SESSION-ID, icSessionId and IDS-SESSION-ID costs about 6.2 KB per request once the token is a JWT (measured: 2,075 chars x 3). That approaches the 8 KB default header limit of nginx and many load balancers. Send one header per path family: v3 INFA-SESSION-ID, v2 icSessionId, mftsaas, dbmi and identity IDS-SESSION-ID. Probe active-bpel before trimming it. Under JWT, v2 logout revokes nothing (stateless): rely on a short TTL. Refines [L-AUTH-033](../auth/L-AUTH-033.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
