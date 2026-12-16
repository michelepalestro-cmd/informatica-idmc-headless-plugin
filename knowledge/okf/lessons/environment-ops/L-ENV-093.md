---
type: "IDMC Lesson"
title: "Reach a PostgreSQL that sits only on an internal Docker network from a Secure Agent on another VM: a socat proxy narrowed by range=, a pinned proxy address and a DOCKER-USER drop"
description: "When the database container is attached only to an `internal` Docker network, the Secure Agent on another VM cannot reach it."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-093"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reach a PostgreSQL that sits only on an internal Docker network from a Secure Agent on another VM: a socat proxy narrowed by range=, a pinned proxy address and a DOCKER-USER drop

When the database container is attached only to an `internal` Docker network, the Secure Agent on another VM cannot reach it. Do not re-network or restart the database. Run a small proxy container (socat, read-only, all capabilities dropped, non-root) attached to that internal network and to its own bridge, and publish it only on the host's private address. As built first, it was open to every VM in the subnet and every container on the host. Three measures close it: (1) `TCP4-LISTEN:<port>,fork,reuseaddr,range=<agent ip>/32`, which works because Docker's DNAT keeps the client's source address; (2) a fixed address for the proxy on the internal network, chosen outside the low range the network's IPAM hands out, so pg_hba can admit exactly that address and only the integration role; and (3) an iptables DOCKER-USER rule that drops the published port unless the source is the agent. The database's pg_hba sees the proxy's internal address, never the agent's, so an hba line keyed on the internal subnet admits anything that comes through the proxy. The DOCKER-USER rule does not survive a host reboot; re-apply it from the same script. Also turn IP masquerade off on the proxy's own bridge, so the proxy cannot reach out.

# Evidence

before: proxy reachable from other VMs in the /24 and from local containers; after range= + pinned address + DOCKER-USER drop: only the agent host gets a PostgreSQL answer, other roles from the proxy address are rejected by pg_hba, and all 10 IDMC connection tests pass[^evidence]

[^evidence]: Field evidence
