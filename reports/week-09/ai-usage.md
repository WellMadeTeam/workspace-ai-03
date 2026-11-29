# AI usage — Week 09

## Tools

Codex with the caveman skill for concise wording, shell commands, Orca browser CLI for code analysis, implementation, and local verification.

## What we used them for

- Read Assignment 9 and course rules, drafted the Sprint 9 plan, created and scheduled task issues, and opened PR #443 for #430.
- Codex investigated the member's failing Markdown examples, implemented newline cleanup for new and saved AI replies, corrected excessive spacing, and added table rendering with `remark-gfm`.
- Codex revised the implementation after each correction and checked the actual saved replies through the local API and browser.
- Codex drafted the #435 review script from course rules and public evidence, covering usability results, limitations, eight findings, UATs, and handoff expectations.

## What we did with the output

- The member set scope, deadline, and ownership, requested shorter wording, and excluded the QR-01 recheck.
Codex applied those corrections, checked issue fields, fixed Markdown spacing, and ran Markdown lint and MkDocs successfully.
- The first fix only cleaned newly generated replies, so it did not repair the member's saved example; cleanup was then added when loading AI replies without changing stored text.
- For #435, incorporated the member’s preliminary 27 November, 09:00 UTC+3 slot; Markdown lint, local links, and structure checks passed.

## What was not used

- The initial plan was too long and included an unwanted QR-01 recheck; both were corrected.
- The initial scanner was longer than the member wanted and was replaced with a shorter regex-based function while retaining the tests.
