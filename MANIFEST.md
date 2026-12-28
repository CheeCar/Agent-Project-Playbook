# MANIFEST.md · Which files each package carries

This file holds: the list the export script builds the two packages from.

When to read: when a kit file is added, removed, or renamed; before exporting.

Name: `agent-project-playbook`. The two zip files are `<name>-existing-v<version>.zip` and `<name>-new-v<version>.zip`; the version and its date are the top entry of `kit/CHANGELOG.md`.

Each package has `zh/` and `en/`, laid out the same, and `LICENSE` beside them. Every row applies to both languages, except the last: `LICENSE` is the one at the top of the repository. "Word: yes" means a `.docx` of the same name is made from the `.md` and put beside it. Files that both packages carry from the same row have the same checksums.

| File under `src/zh/` and `src/en/` | In the package as | existing | new | Word |
|---|---|---|---|---|
| `existing/HANDOFF.md` | `HANDOFF.md` | yes | no | yes |
| `new/HANDOFF.md` | `HANDOFF.md` | no | yes | yes |
| `template/AGENTS.md` | the same path | yes | yes | no |
| `template/STANDING_INSTRUCTIONS.md` | the same path | yes | yes | no |
| `template/dev-docs/STATUS.md` | the same path | yes | yes | no |
| `template/dev-docs/TODO.md` | the same path | yes | yes | no |
| `template/dev-docs/WORKFLOW.md` | the same path | yes | yes | no |
| `template/dev-docs/TASKS.md` | the same path | yes | yes | no |
| `template/dev-docs/PRIVACY.md` | the same path | yes | yes | no |
| `template/dev-docs/DECISIONS.md` | the same path | yes | yes | no |
| `template/dev-docs/ARCHITECTURE.md` | the same path | yes | yes | no |
| `template/dev-docs/MAINTENANCE.md` | the same path | yes | yes | no |
| `template/dev-docs/SWITCHING.md` | the same path | yes | yes | no |
| `template/dev-docs/CHECKUP.md` | the same path | yes | yes | no |
| `template/dev-docs/DESIGN_RULES.md` | the same path | yes | yes | no |
| `template/notes/README.md` | the same path | yes | yes | no |
| `template/notes/DEV_LOG.md` | the same path | yes | yes | no |
| `template/notes/PENDING.md` | the same path | yes | yes | no |
| `template/notes/BRING_BACK.md` | the same path | yes | yes | no |
| `template/notes/RECEIVED_FILES.md` | the same path | yes | yes | no |
| `template/notes/LEFTOVERS.md` | the same path | yes | yes | no |
| `template/notes/keep-lists/EXAMPLE.md` | the same path | yes | yes | no |
| `phases/00_Kickoff.md` | the same path | yes | yes | yes |
| `phases/01_Project_Audit.md` | the same path | yes | yes | yes |
| `phases/02_Optimization_and_Consolidation.md` | the same path | yes | no | yes |
| `phases/03_Final_Verification.md` | the same path | yes | yes | yes |
| `phases/04_Handover_and_Reuse.md` | the same path | yes | yes | yes |
| `phases/05_Recalibration.md` | the same path | yes | yes | yes |
| `owner/QUICK_REFERENCE.md` | the same path | yes | yes | yes |
| `owner/GLOSSARY.md` | the same path | yes | yes | yes |
| `owner/OWNER_PROFILE.md` | the same path | yes | yes | yes |
| `owner/PRACTICE_RECORD.md` | the same path | yes | yes | yes |
| `owner/CARRY_OVER.md` | the same path | yes | yes | yes |
| `LESSONS.md` | the same path | yes | yes | yes |
| `kit/GENERATOR_PROMPT.md` | the same path | yes | yes | no |
| `kit/CHANGELOG.md` | the same path | yes | yes | no |
| `LICENSE` | `LICENSE`, beside `zh/` and `en/` | yes | yes | no |
