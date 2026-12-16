---
type: "IDMC Lesson"
title: "Inside an MDM export package: MDM_BUSINESS_ENTITY/.dat is JSON with order[] and exportedMetadataObjects (businessEntity, matchConfig, sourceRankingTemplate)"
description: "A B360 export lists objectType `MDM_BUSINESS_ENTITY`, `MDM_REFERENCE_ENTITY`, `MDM_SRC_SYSTEM`, `RULE_SPECIFICATION`, `VERIFIER` and `Project` under `/Explore/<Customer360|Product360|Supplier360|Reference360|Business360…"
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-095"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Inside an MDM export package: MDM_BUSINESS_ENTITY/.dat is JSON with order[] and exportedMetadataObjects (businessEntity, matchConfig, sourceRankingTemplate)

A B360 export lists objectType `MDM_BUSINESS_ENTITY`, `MDM_REFERENCE_ENTITY`, `MDM_SRC_SYSTEM`, `RULE_SPECIFICATION`, `VERIFIER` and `Project` under `/Explore/<Customer360|Product360|Supplier360|Reference360|Business360>`. The package also carries a `ContentsofExportPackage_<name>.csv` (objectPath, objectName, objectType, id). `<Entity>.MDM_BUSINESS_ENTITY.dat` is JSON `{order:[...], exportedMetadataObjects:{<guid>:{metadataType, payload}}, rootGuid}` holding a `businessEntity` (`field[]` with eClass `http://informatica.com/mdm/v2/Core#//TextField|FieldGroup|LookupField|DateField|BusinessEntityReferenceField|URLField`, a `_meta` system group, and lookups pointing at `rdm.value.be.<id>` Code fields), a `matchConfig` and a `sourceRankingTemplate`. A `.MDM_REFERENCE_ENTITY.dat` holds `exportedRda{id,name,frsFolderId,codeValueBeGuid,defaultCodeList{id,name}}`. `exportMetadata.v2.json` adds `providerLevelValidator.MDM[].solutionsToValidate` with per-solution versions (b360, c360, p360, s360, r360). Refines [L-MDM-013](../mdm/L-MDM-013.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
