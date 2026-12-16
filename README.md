# One Policy, Three Callers

**Rubber Duck Practitioner Lab · AI Code Refactoring · Season 01**

Quill Billing quotes a customer in the web app, imports the same order from a spreadsheet, and charges it again when the contract renews. A request to change one pricing rule currently means editing three pathways. Your client wants one place to update a common rule and a guarantee that its historical customer contracts will be respected on the assessed inputs.

**Time box:** 90–150 minutes. Python 3.9+ with standard library only. From the repository root, run `python3 -m unittest discover -s tests -v`. The starter suite passes. Read [the contracts](CONTRACTS.md) and [the submission form](SUBMISSION.md) before choosing a design.

On Windows, run `py` or `python` wherever this README says `python3`. Typing `python3` there opens the Microsoft Store prompt instead.

## How to take this assessment

The assessments are always open, free to enter and self-paced. There is no cap on participants. Choose any one, two or all three tracks on the Rubber Duck program website. You can start with this repository and work on your own schedule. The time estimate is a guide to the work involved. Each submission is assessed against its own edition and starting revision.

1. Choose your track and record the edition. For this Git checkout, run `git rev-parse s01-async-v1` to capture the starting commit.
2. Run the public starter checks, investigate with Rubber Duck and prepare the work listed below. Keep your report, patch and evidence private during the assessment. The starter repository is public.
3. Use the private submission field on the program website to send your artifacts or a reviewer-accessible private link. Identify the track, edition and starting commit. A public pull request on the challenge repository is unnecessary.
4. The reviewer runs independent automated checks and scores the published rubric asynchronously. If anything needs clarification, you can explain it in writing. You can complete the entire assessment without a call or interview.

The **optional $20 UX study** is a separate written activity. Describe what you tried in Rubber Duck, where the UX helped or blocked you, and how you would use it in your work. A documented blocker is valid feedback. Completing this study is independent of taking or passing a challenge.

## Assignment

1. Use Rubber Duck to find each public entry point and trace its path from input through rule selection to the emitted quote. Record the starting commit or supplied snapshot ID. Select one decision where the evidence changed or confirmed your design.
2. Before refactoring, characterize cases that could expose a change in quoting behavior. Record the exact inputs, expected output and command. Preserve those tests while changing the implementation.
3. Refactor the pricing code. A client should be able to change a common rule in a single place while the three callers retain their documented contracts. Decide which differences belong with the interface and which belong to pricing policy. You own the design.
4. Commit a focused patch. Show what improved between the two revisions. A reviewer will replay the original contracts and try a fresh change to a shared pricing rule on your submission.

## Software grades and professional score

| Grade | Observable criterion |
| --- | --- |
| C · starting point | A common policy change requires independent edits to pricing rules in three call paths. |
| B · maintainable | There is a single authoritative implementation of the common rules. All three entry points preserve their external behavior for the assessed cases, including historical contracts. |
| A · extensible | B plus an independent reviewer can add the specified new tier as a single localized policy change. All three entry points immediately apply it and existing contract checks stay green. |

Each grade describes the software at that revision. Your individual score covers baseline and call-path mapping (20), contract preservation (30), refactoring and extensibility (25), characterization and regression tests (15), and Rubber Duck evidence and design reasoning (10). Passing requires **80/100**, software at grade B or A, and the mandatory contract checks. The reviewer evaluates the quality of the change, irrespective of how many lines or files you remove. Production code must work away from the test harness and must not depend on test fixtures.

## Private submission checklist

- Completed [submission form](SUBMISSION.md) with the edition, starting SHA, patch or final SHA, three original call paths, your Rubber Duck evidence and independent check.
- Focused patch or reviewer-accessible private branch with the original starter tests intact and your new characterization tests alongside them.
- Inputs, expected and observed before/after outputs, baseline and final test commands, and evidence for the software grade you claim. Include one design trade-off or limit.

Credential: **Rubber Duck Certified AI Code Refactoring Practitioner (DeSlop)**.

## Credential and optional credits

Passing earns this track’s Rubber Duck credential with the edition and exact score. **With distinction** requires at least 90/100 and every passing criterion. You decide whether to share a verified credential.

The program offers two independent grants of product credits. Sharing an earned credential in a disclosed public LinkedIn post qualifies for credits equal to three monthly allowances. Evidence of an accepted contribution to a third-party open-source repository with at least 1,000 GitHub stars, showing how you used Rubber Duck, qualifies for a second three-allowance grant. Submit that proof privately; an extra social post is optional. Each grant can be redeemed once per person across all tracks, for a combined maximum of six monthly credit allowances. See the program rules on the Rubber Duck website for current credit amounts, validity, qualifying evidence and claim instructions.
