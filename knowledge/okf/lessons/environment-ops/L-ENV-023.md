---
type: "IDMC Lesson"
title: "The agent shell mangles backslashes in heredocs, sed and inline Python"
description: "Code passed through shell heredocs, sed or `python -` strings lost its backslash escapes: `\\b` in a regex became a literal backspace byte (0x08), `\\p` and `\\s` disappeared, and a `replace()` meant to escape newlines bec…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-023"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The agent shell mangles backslashes in heredocs, sed and inline Python

Code passed through shell heredocs, sed or `python -` strings lost its backslash escapes: `\b` in a regex became a literal backspace byte (0x08), `\p` and `\s` disappeared, and a `replace()` meant to escape newlines became a byte-for-byte no-op. Write regex-bearing files with the file-editing tools, use forward slashes in paths, quote heredocs (`<<'EOF'`) so `$` and backslashes reach the remote shell unchanged, and scan for control characters (`grep -P '\x08'`) before deploying. Windows-authored scripts break on Linux hosts in three more ways: Python `open(p, 'w')` on Windows writes CRLF, so a shell script written that way fails on the agent host with `$'\r': command not found` (write with `newline='\n'`, or `newline=''` to keep the source's endings, keep the live file's newline style when patching, and check with `bash -n` before deploying); Git Bash `grep -c $'\r'` miscounts carriage returns (count them on the bytes in Python); and a write to a file with the Windows Hidden attribute fails or drops the attribute (`attrib -h` first, `+h` after). Inside quoted heredocs the shell still turned `\\` into `\`: write scripts with the file tools and use `chr(92)` where a script must emit a backslash.

# Evidence

A 0x08 byte found in an expression about to be deployed; an od -c dump showed the no-op replace; a deployed shell script failed on CRLF and was fixed with newline='\n' and bash -n, and a rewritten config file lost its hidden attribute (2026-10-01 to 2026-10-03)[^evidence]

[^evidence]: Field evidence
