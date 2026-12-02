# One Policy, Three Callers

**Rubber Duck Practitioner Lab · AI Code Refactoring · Season 01**

Quill Billing quotes a customer in the web app, imports the same order from a spreadsheet, and charges it again when the contract renews. A request to change one pricing rule currently means editing three pathways. Your client wants one place to update a common rule and a guarantee that its historical customer contracts will be respected on the assessed inputs.

**Time box:** 90–150 minutes. Python 3.9+ with standard library only. From the repository root, run `python3 -m unittest discover -s tests -v`. The starter suite passes. Read [the contracts](CONTRACTS.md) and [the submission form](SUBMISSION.md) before choosing a design.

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

Submit the patch, completed submission form and reproducible test commands to the program reviewer. Keep the starter tests intact; add your own alongside them. The program accepts a local patch or private assessment branch.

Credential: **Rubber Duck Certified AI Code Refactoring Practitioner (DeSlop)**.

The issuer records the edition and exact score. Scores from 90 to 100 receive the designation **with distinction** when all passing criteria are met. Submit the work privately to the designated reviewer.
