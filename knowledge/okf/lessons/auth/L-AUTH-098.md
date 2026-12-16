---
type: "IDMC Lesson"
title: "Azure Native IDMC signup: 'Partner signup failed ... Unexpected error occurred' on every variation from a personal-account Sponsorship tenant"
description: "Once Azure-side validation passed, every create or link-existing-org attempt failed about 1-4 minutes in, inside Informatica's signup step, with 'Object reference not set to an instance of an object' or 'Partner signup…"
tags: ["auth", "wall"]
x-idmc-id: "L-AUTH-098"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-10"}]
stale_after: "2027-03-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure Native IDMC signup: 'Partner signup failed ... Unexpected error occurred' on every variation from a personal-account Sponsorship tenant

Once Azure-side validation passed, every create or link-existing-org attempt failed about 1-4 minutes in, inside Informatica's signup step, with 'Object reference not set to an instance of an object' or 'Partner signup failed ... Unexpected error occurred. Please try again later' and no detail. Varying Azure region, Informatica Region value, email (personal, plus-alias, corporate domain), UPN form, company domain and new-versus-link did not change it; Owner role, complete profile, accepted terms and registered providers were all in place. The likely trigger is the tenant type (a personal Microsoft account in a default directory on a Sponsorship subscription), unconfirmed. Do not keep retrying: send the operation ids to Informatica's Azure Native team, or use a company Entra tenant with a pay-as-you-go or enterprise subscription; existing IDMC orgs remain the free route.

# Evidence

Failures across 3 Azure regions, 3 Informatica Region values, 3 emails, plain and #EXT# UPN, link to an existing org; 0 charges; all test resources deleted (2026-11-10)[^evidence]

[^evidence]: Field evidence
