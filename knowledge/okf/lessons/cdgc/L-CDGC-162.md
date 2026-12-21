---
type: "IDMC Lesson"
title: "SharePoint Online catalog source: connection URL = the tenant root, Subsite URL = the full site URL"
description: "The catalog's SharePoint Online scanner asks Azure AD for a token whose resource is the connection URL."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-162"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SharePoint Online catalog source: connection URL = the tenant root, Subsite URL = the full site URL

The catalog's SharePoint Online scanner asks Azure AD for a token whose resource is the connection URL. With the site URL there (`https://<tenant>.sharepoint.com/sites/<site>`) the scan fails with AADSTS500011 (resource principal not found); with the tenant root as URL and a relative subsite (`sites/<site>`) it fails with 'no protocol: sites/<site>/_api/web'. Set URL = `https://<tenant>.sharepoint.com` and Subsite_URL = the full site URL. A catalog source create that omits any Scanner Configuration option answers 500: send all of them (Partition Detection false). The scan then catalogs the site, its libraries, folders and documents.

# Evidence

two failed scans with those two errors, then a completed Metadata Extraction of a site with 6 folders and 27 documents[^evidence]

[^evidence]: Field evidence
