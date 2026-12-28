# ARCHITECTURE.md · Architecture

This file holds: the parts, how data flows, outside things, check entry points.

When to read: before changing the structure or adding a new part.

This file follows the real code: when the structure changes, change this in the same change; at checkups, compare it with the code (`dev-docs/CHECKUP.md` Section 3). Which languages and frameworks are used is in `AGENTS.md` Section 5; why they were chosen is recorded as a decision.

## 1. Parts and folders

> Fill-in note: fill in after kickoff step 4, one part per line.

- With a user interface: the part that computes things is written separately from the interface; the computing part doesn't touch the interface, can be tested on its own, and has an entry point that can be checked without opening the interface.
- Each code file starts with a sentence or two on what it does now, without its history (files that can't hold comments don't need one); these words ship with the code, so they follow the privacy baseline (`AGENTS.md` 6.1 item 2). This file doesn't explain the code file by file; it holds only what the code can't show: why it is split this way, and what constraints hold between the parts. File-by-file text here falls out of step as soon as the code changes. For a full table of files, generate it with a script from the file headers.

| Part | What it does | Where it is |
|---|---|---|

## 2. How data flows

> Fill-in note: where the data comes from, where it is stored, how it gets in front of the user, one step per line. For projects that store users' things, say where and in what form.

## 3. Outside things used

> Fill-in note: the libraries, data, and services used, one per line; if there are none, write "none".

- Before using someone else's thing, first check whether something ready-made exists, then see what its license requires (read the original license text, `dev-docs/PRIVACY.md` Section 2); also see where it comes from, whether someone looks after it over time, and whether many people use it, check its name letter by letter, and don't use anything of unclear origin. Adding, removing, and upgrading dependencies follows `AGENTS.md` 6.4.

| Thing | What it is used for | License | Needs a key or account, and whose |
|---|---|---|---|
| `<library, data, or service>` | | | |

## 4. Check entry points and tests

> Fill-in note: how to run the entry points and where the tests are, written as they really are.

- With a user interface, check through the entry point from Section 1: give it input and see whether what it computes is right.
- Tests and trials use made-up data and a separate place to store it, and don't touch the owner's real data, accounts, and settings (`AGENTS.md` Section 7).
- For a new test, check two things: break what it is meant to protect, and it must fail; rename things inside without changing what the code does, and it must still pass. If either doesn't hold, change the test.
- For operations in the program that can be canceled or retried (for example, saving or exporting files in the background), tests look at the original file, the name of the output file, and the final state: a canceled or failed operation does not report success; the original file stays unchanged; a late result from an older run does not overwrite a newer one. Once such a bug has happened, first add a test that follows the path of the failure, and run it every time from then on.
- What each verification tier runs is in `dev-docs/WORKFLOW.md` Section 4.
