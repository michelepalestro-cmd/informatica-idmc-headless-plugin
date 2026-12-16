---
type: "IDMC Lesson"
title: "Tokens in git remote URLs leak; use a credential helper and short-lived tokens"
description: "A token embedded in a git remote URL sits in plaintext in `.git/config`, shows in process listings and is printed by `git remote -v` into any session log."
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-043"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tokens in git remote URLs leak; use a credential helper and short-lived tokens

A token embedded in a git remote URL sits in plaintext in `.git/config`, shows in process listings and is printed by `git remote -v` into any session log. Use a credential helper that reads a 0600 file, or mint a short-lived token, push, revoke it and scrub it from the remote URL (a `trap ... EXIT` makes the revoke unconditional). Self-hosted GitLab tokens can contain a `.`, so extract them with `sed -n 's/^PATOKEN=//p'` rather than a `glpat-[A-Za-z0-9_-]+` regex that stops at the dot and yields a truncated token that fails with 401.

# Evidence

A remote-URL token was printed into a session log and rotated; the successor was revoked after the push[^evidence]

[^evidence]: Field evidence
