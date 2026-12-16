---
type: "IDMC Lesson"
title: "An expired-certificate error on one workstation can be a stale hosts-file entry, not the server"
description: "When a site shows `NET::ERR_CERT_DATE_INVALID` (and HSTS blocks click-through) on one machine only, check the client's name resolution before touching servers."
tags: ["environment-ops", "gotcha", "443"]
x-idmc-id: "L-ENV-072"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An expired-certificate error on one workstation can be a stale hosts-file entry, not the server

When a site shows `NET::ERR_CERT_DATE_INVALID` (and HSTS blocks click-through) on one machine only, check the client's name resolution before touching servers. A manual entry in the Windows hosts file (`C:\Windows\System32\drivers\etc\hosts`), often added to get around a corporate DNS filter, survives a server migration and keeps the name pinned to the old, retired host, whose certificate later expires. Diagnose: (1) `grep -i <host> /c/Windows/System32/drivers/etc/hosts`; (2) compare `openssl s_client -connect <host>:443 -servername <host>` (which uses the hosts file) with `openssl s_client -connect <public-dns-ip>:443 -servername <host>`: the same SNI with a different certificate means resolution has diverged; (3) compare `nslookup <host> <public-resolver-ip>` with `python -c "import socket;print(socket.gethostbyname('<host>'))"`. Fix: back up the file, correct or remove the stale block to match public DNS and run `ipconfig //flushdns` (double slash in git-bash); verify with `curl --resolve <host>:443:<ip> https://<host>/` (expect 200 and `ssl_verify_result=0`), then clear the browser's HSTS policy for the domain (`chrome://net-internals/#hsts` or `edge://net-internals/#hsts`). Before handing the user an elevated step, test whether your own shell can write the file: in the observed setup it could, which disproved an untested assumption that admin rights were needed.

# Evidence

The stale target's certificate had expired while the current host served a valid one; after the hosts fix curl returned 200 with ssl_verify_result=0; the shell write succeeded on the first attempt[^evidence]

[^evidence]: Field evidence
