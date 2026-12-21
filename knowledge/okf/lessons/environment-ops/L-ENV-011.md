---
type: "IDMC Lesson"
title: "Corporate egress rotates, so IP-pinned firewall rules go stale"
description: "Outbound traffic can leave through a proxy pool whose address changes mid-session (different /24s)."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-011"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Corporate egress rotates, so IP-pinned firewall rules go stale

Outbound traffic can leave through a proxy pool whose address changes mid-session (different /24s). Symptoms: SSH and admin ports that worked minutes ago time out while the public app still returns 200, and a rule you just added seems to do nothing. Sample egress per destination (an echo service may be on a bypass list), confirm ownership with RDAP (`https://rdap.arin.net/registry/ip/<ip>`), and prefer a jump host, a tailnet or a control-plane channel over allowlisting a shared proxy range (a /24 is a compromise worth flagging). If you do widen a rule, add whole ranges additively, and relaunch subagents after the fix rather than resuming them, because their cached results are the failed ones. ICMP is often blocked, so ping loss does not mean down.

# Evidence

Egress rotated mid-session during an agent install and throughout a week of VM work[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-ENV-054](../environment-ops/L-ENV-054.md)
