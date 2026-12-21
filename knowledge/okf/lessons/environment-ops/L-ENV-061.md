---
type: "IDMC Lesson"
title: "Tableau: a sheet added to a dashboard by XML needs a window AND a dashboard viewpoint, or publish fails 400011"
description: "Adding a worksheet to a dashboard by editing the TWB needs three things: the worksheet, a `<window class='worksheet' name=...>` entry, and a `<viewpoint name=...>` inside the dashboard window's viewpoints."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-061"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau: a sheet added to a dashboard by XML needs a window AND a dashboard viewpoint, or publish fails 400011

Adding a worksheet to a dashboard by editing the TWB needs three things: the worksheet, a `<window class='worksheet' name=...>` entry, and a `<viewpoint name=...>` inside the dashboard window's viewpoints. Without the viewpoint, REST publish fails in about 4 minutes with 400011 'Dashboard references sheet X which has no visual representation in the workbook'. Worksheet shading defaults to white, so a sheet placed on a coloured band needs `<style-rule element='table'><format attr='background-color' .../>`. On a fixed-size dashboard in one layout-basic container, zone x/y/w/h are in 1/100000 of the dashboard size: split a caption zone by narrowing it and placing the new zone in the freed width; growing the page means raising the size and rescaling every zone's y and h.

# Evidence

first publish 400011; same file + viewpoints published OK; 5 split zones rendered[^evidence]

[^evidence]: Field evidence
