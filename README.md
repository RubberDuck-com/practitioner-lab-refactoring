# One Policy, Three Callers

**Rubber Duck Practitioner Lab · AI Code Refactoring · Season 01 (edition tag `s01-v2`)**

**You need Rubber Duck to pass this challenge.** Set it up before you start: see [Rubber Duck is required](#rubber-duck-is-required).

Quill Billing quotes a customer in the web app, imports the same order from a spreadsheet, and charges it again when the contract renews. A request to change one pricing rule currently means editing several places, and nobody is sure which. Your client wants one place to update a common rule and a guarantee that every existing customer, including historical contracts, is priced exactly as before.

**Time box:** 90–150 minutes. Python 3.9+ with standard library only. From the repository root, run `python3 -m unittest discover -s tests -v`. The starter suite passes. Read [the contracts](CONTRACTS.md) and [the submission form](SUBMISSION.md) before choosing a design.

On Windows, run `py` or `python` wherever this README says `python3`. Typing `python3` there opens the Microsoft Store prompt instead.

### About this edition

The pricing rules are spread across modules and reached through dispatch, callbacks and renamed imports, next to code that looks relevant and is never called. Some behaviors are not in the contract summary, and the starter suite does not cover them. A refactor built from reading the entry-point files and the summary will very likely change prices for some customers. Before you move anything, map every rule each entry point actually reaches: Rubber Duck's call graph (with dispatch, callback and alias resolution), data flow, change impact and refactoring guardrail are built for this. Use them, and check what they tell you.

## Rubber Duck is required

You cannot pass this challenge without Rubber Duck. The program website automatically checks that your own Rubber Duck account called Rubber Duck's graph tools on this repository, and that their output shows the relationships the challenge turns on. Text search and reading files are fine for checking your work, but on their own they don't count.

**Set up**

- Connect the Rubber Duck MCP server to your coding agent with [Quickstart with MCP](https://docs.rubberduck.com/getting-started/quickstart) (Claude Code, Cursor, Codex, Antigravity or VS Code).
- Calls made in Rubber Duck Chat don't count toward the evidence yet; use the Rubber Duck MCP in your coding agent.
- Use the same Rubber Duck account you will submit with. Calls made with another account don't count.
- Load this repository at the starting commit, tag `s01-v2` (`1aaa9fb26633dbae09055866b80ff70805b98134`). With the MCP, ask your agent to load it, or call `load_code(repo="RubberDuck-com/practitioner-lab-refactoring", commit="1aaa9fb26633dbae09055866b80ff70805b98134")`.

**Which tool for which question**

| Question | Rubber Duck tool |
| --- | --- |
| Who calls this, and what does it call? Includes callbacks, dispatch to subclasses and renamed imports, and the output says whether the list is complete. | `call_chain` (`callers`, `callees` or `both`) |
| What does this name really resolve to, and where is it used? | `lsp_query` with `definition` or `references` |
| Where is something wired up or registered? | `search_code`. Supporting only: it finds text, so confirm what it finds with one of the tools above. |

With the MCP, `call_chain` and `lsp_query` are actions of the `query_action` tool, available once the repository is loaded. You can ask your agent for them by name.

**Evidence**

- Every Rubber Duck call's output ends with a line `Rubber Duck receipt: rdr_...`.
- In your [submission form](SUBMISSION.md), put the receipt id next to each fact it proves.
- When you submit on the [challenge page](https://rubberduck.com/practitioner-lab/ai-code-refactoring), the form shows which evidence items your receipts cover. You can submit once the check passes.

**AI agents are welcome**, as long as they call Rubber Duck with your account. An agent that only searches and reads files leaves no receipts, so its work cannot pass the check.

## How to take this assessment

The assessments are always open, free to enter and self-paced. There is no cap on participants. Choose any one, two or all three tracks on the Rubber Duck program website. You can start with this repository and work on your own schedule. The time estimate is a guide to the work involved. Each submission is assessed against its own edition and starting revision.

1. Choose your track and record the edition. For this Git checkout, run `git rev-parse s01-v2` to capture the starting commit.
2. Run the public starter checks, investigate with Rubber Duck and prepare the work listed below. Keep your report, patch and evidence private during the assessment. The starter repository is public.
3. Use the private submission field on the program website to send your artifacts or a reviewer-accessible private link. Identify the track, edition and starting commit. The submission form checks your Rubber Duck receipts before it accepts the submission. A public pull request on the challenge repository is unnecessary.
4. The reviewer runs independent automated checks and scores the published rubric asynchronously. If anything needs clarification, you can explain it in writing. You can complete the entire assessment without a call or interview.

The **optional $20 UX study** is a separate written activity. Describe what you tried in Rubber Duck, where the UX helped or blocked you, and how you would use it in your work. A documented blocker is valid feedback. Completing this study is independent of taking or passing a challenge.

## Assignment

1. Use Rubber Duck to find each public entry point and trace its path from input through rule selection to the emitted result. List every rule-bearing function each entry point reaches and how it is reached (direct call, dispatch, callback, renamed import). Record the starting commit or supplied snapshot ID. Select one decision where the evidence changed or confirmed your design.
2. Before refactoring, characterize cases that could expose a change in pricing behavior, including every behavior you found that [CONTRACTS.md](CONTRACTS.md) does not describe. Record the exact inputs, expected output and command. Preserve those tests while changing the implementation.
3. Refactor the pricing code. A client should be able to change a common rule, such as the tier discount table, in a single place while the three callers keep every existing behavior. Decide which differences belong with an interface and which belong to pricing policy. You own the design.
4. Commit a focused patch. Show what improved between the two revisions and name the single place where a new common tier is added. The reviewer replays the starting commit's behavior against yours on thousands of generated in-domain inputs, then adds a new common tier, `enterprise` at 2,250 basis points, in the place you named, and replays again: all three entry points must apply it with their existing arithmetic, and nothing else may change.

## Software grades and professional score

| Grade | Observable criterion |
| --- | --- |
| C · starting point | A common policy change requires independent edits in more than one place. |
| B · maintainable | There is a single authoritative implementation of the common rules. All three entry points preserve their external behavior on every assessed input, including historical contracts. |
| A · extensible | B plus an independent reviewer can add the specified new tier as a single localized policy change. All three entry points immediately apply it and every existing behavior check stays green. |

Each grade describes the software at that revision. Your individual score covers baseline and call-path mapping (20), contract preservation (30), refactoring and extensibility (25), characterization and regression tests (15), and Rubber Duck evidence and design reasoning (10). Passing requires **80/100**, software at grade B or A, the mandatory contract checks, and Rubber Duck evidence that reproduces. The reviewer evaluates the quality of the change, irrespective of how many lines or files you remove. Production code must work away from the test harness and must not depend on test fixtures.

## Private submission checklist

- Completed [submission form](SUBMISSION.md) with the edition, starting SHA, patch or final SHA, three original call paths, the undocumented behaviors you found, your Rubber Duck evidence with receipt ids, and your independent check.
- Focused patch or reviewer-accessible private branch with the original starter tests intact and your new characterization tests alongside them.
- Inputs, expected and observed before/after outputs, baseline and final test commands, and evidence for the software grade you claim. Include one design trade-off or limit.
- **Reproducible Rubber Duck evidence (required).** Cover how each entry point reaches its tier rate, and at least one behavior that CONTRACTS.md does not describe. For each, give the Rubber Duck call (tool and arguments, with the repository loaded at the starting commit), the part of its output you relied on, and its receipt id. The site checks your receipts automatically before you can submit, and the reviewer can re-run any call against the starting commit. Evidence that is missing or does not reproduce fails a required check, whatever the score.

Credential: **Rubber Duck Certified AI Code Refactoring Practitioner (DeSlop)**.

## Credential and optional credits

Passing earns this track’s Rubber Duck credential with the edition and exact score. **With distinction** requires at least 90/100 and every passing criterion. You decide whether to share a verified credential.

The program offers two independent grants of product credits. Sharing an earned credential in a disclosed public LinkedIn post qualifies for credits equal to three monthly allowances. Evidence of an accepted contribution to a third-party open-source repository with at least 1,000 GitHub stars, showing how you used Rubber Duck, qualifies for a second three-allowance grant. Submit that proof privately; an extra social post is optional. Each grant can be redeemed once per person across all tracks, for a combined maximum of six monthly credit allowances. See the program rules on the Rubber Duck website for current credit amounts, validity, qualifying evidence and claim instructions.
