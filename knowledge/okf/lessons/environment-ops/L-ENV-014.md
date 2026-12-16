---
type: "IDMC Lesson"
title: "False 'site down' readings from DNS, SNI and TLS"
description: "A sandbox or corporate VPN that blocks outbound DNS (port 53) makes healthy hosts look down: pin the address with `curl --resolve <host>:443:<ip> https://<host>/`, use DNS-over-HTTPS, or check from the host itself."
tags: ["environment-ops", "gotcha", "403"]
x-idmc-id: "L-ENV-014"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-09"}]
stale_after: "2027-01-07"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# False 'site down' readings from DNS, SNI and TLS

A sandbox or corporate VPN that blocks outbound DNS (port 53) makes healthy hosts look down: pin the address with `curl --resolve <host>:443:<ip> https://<host>/`, use DNS-over-HTTPS, or check from the host itself. A reverse proxy with SNI virtual hosts and no catch-all answers an IP-only probe with an immediate TLS internal_error, and `curl -k https://localhost/...` can return 000 for the same reason (test with the right Host header from inside the proxy container). A zone wildcard record pointing at another server swallows a new subdomain until it gets its own explicit record. Allow about 10 s for slow root pages. Address translation adds two more false readings. No hairpin: a VM, or a container on it, that calls its own public IP or hostname can fail because the cloud does not route that traffic back to the same VM; a server-side OIDC token exchange through the public identity-provider URL failed while browsers worked, so use the internal service URL for back-channel calls, keep the public issuer for browsers and accept both issuers, and give a Secure Agent connection to a database on the same host localhost or the Docker network alias, never the public name. Docker SNAT: with `userland-proxy`, requests to the public IP from the host itself arrive with the bridge gateway as their source, so a reverse-proxy source-IP allowlist answers 403 in local tests while real clients keep their own IP: test allowlists from a genuinely external client.

# Evidence

False 'down' readings corrected with --resolve and Host-header probes; a back-channel token exchange failed through the public address and passed on the internal URL, and proxy logs showed the bridge gateway as the source of local calls (2026-09-09)[^evidence]

[^evidence]: Field evidence
