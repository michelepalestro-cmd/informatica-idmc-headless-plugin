---
type: "IDMC Lesson"
title: "Creating an IDMC org through the Azure Native ISV service first fails on the Entra user profile and on a Marketplace purchase block"
description: "The create validation rejected the user with 'Business Phone Number is not in the expected format (10-25 characters...)."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-096"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-10"}]
stale_after: "2027-03-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Creating an IDMC org through the Azure Native ISV service first fails on the Entra user profile and on a Marketplace purchase block

The create validation rejected the user with 'Business Phone Number is not in the expected format (10-25 characters...). CompanyName is empty. Country is empty', then with 'Marketplace is not enabled for the Azure subscription'. Fill business phone, company and country on the Entra user (Graph), and switch the billing profile's Marketplace purchase policy from NotAllowed to AllAllowed only for the attempt: Sponsorship-type credits do not cover Marketplace, so any other Marketplace purchase made meanwhile bills the card. Confirm the plan is the free one before creating, and block purchases again afterwards (verify 0 Marketplace subscriptions remain).

# Evidence

Profile fields saved and read back through Graph; plan 'Informatica CDI' isFree true, isPayg false, price $0, no payment method required; Marketplace re-blocked after every attempt (2026-11-10)[^evidence]

[^evidence]: Field evidence
