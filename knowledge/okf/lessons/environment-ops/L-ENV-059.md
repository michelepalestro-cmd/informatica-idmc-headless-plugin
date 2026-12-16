---
type: "IDMC Lesson"
title: "Office files and PDFs on Windows"
description: "A workbook open in Excel cannot be replaced (`WinError 5`; write a sibling and promote it later) and a document open in Word raises PermissionError on rebuild; Excel COM `Workbooks.Open` can fail with `0x800A03EC` in so…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-059"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-02"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Office files and PDFs on Windows

A workbook open in Excel cannot be replaced (`WinError 5`; write a sibling and promote it later) and a document open in Word raises PermissionError on rebuild; Excel COM `Workbooks.Open` can fail with `0x800A03EC` in some sessions only (a missing system-profile Desktop folder is a strong candidate; set `fullCalcOnLoad` or recalc from a working session); openpyxl never computes formulas and writes `=`-prefixed text as formulas; `pdftotext -layout` can swap table columns (extract by coordinates or read the page image).

# Evidence

Each reproduced on a Windows workstation[^evidence]

[^evidence]: Field evidence
