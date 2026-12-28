# DECISIONS.md · Decision log

This file holds: what was decided and why, append only.

When to read: before making a trade-off; when something is decided; when looking for why it was decided that way.

## 1. How to record

- **Check before making a trade-off**: what has been decided isn't discussed again, and what has been dropped isn't proposed again. Two exceptions: when the owner brings it up; and when the reason it was dropped no longer holds: first say which reason and how it changed, and the owner decides whether to look at it again.
- **Append only**: an existing entry is never rewritten or deleted. To overturn, change, or add to one, append a new entry at the end, saying "overturns decision N", "changes decision N", or "adds to decision N", and why. After finding an entry, search again with its number to see whether later entries have touched it.
- **Only what the owner has agreed to**: the agent's own understanding, suggestions, and guesses don't go in. Ask first; only the part the owner agreed to goes in; what wasn't agreed is written in that matter's plan, marked "suggestion" or "guess". If the result that the owner answered "confirm" to already says what is to be recorded, don't ask a second time. An old decision that an existing project brings along, when it isn't known whether the owner agreed to it, is marked "from the files, not asked", and the mark comes off only when the owner confirms it.
- **Record a matter once it is settled, one entry per matter**: don't append while it is still being discussed; when the owner says "confirm", or the matter reaches a stopping point, merge it into one entry. What gets decided during the discussion goes straight into that matter's own file, as in `AGENTS.md` Section 4.
- **Four things per entry**: what was decided; why; on which day and by whom; which places were changed along with it. The time of day isn't written, and the owner's exact words aren't copied in; they are kept in that matter's own file, and the file name goes here. If the reason wasn't kept, write "reason not recorded"; don't make one up. For what might change later, add half a sentence: when to look at it again. Each entry stays within the limit (`dev-docs/MAINTENANCE.md` Section 4): count it before appending, and if it is over, shorten it first or move the details into that matter's own file; if neither works, ask the owner as in "One entry too long" in `dev-docs/CHECKUP.md` Section 8; once recorded, an entry can't be changed.
- **Not recorded**: the order and steps of a plan (written in that matter's plan; here only which plan is followed); a permission for one time only (recorded in that time's result).
- **Whoever changes a rule file records it**: when a practice changed, append an entry in the same change; don't leave it for another task to fill in (when the work is split among tasks and the decision log is in the main task's charge, write the entry and hand it to the main task to record); fixing a typo or deleting outdated wording gets no decision entry, only a line in the dev log.
- **Before changing a practice, look for the old wording** (`AGENTS.md` Section 4): search with keywords and the number of the decision being changed; also search `STANDING_INSTRUCTIONS.md`, `owner/`, and the tops of the files in `notes/`. Think of all the keywords: everyday wording, names in the code, old numbers; also search for the noun of the thing on its own (for example, when changing how the copy is checked, also search for "copy"), so that the same thing written in other words elsewhere is found too. Two places saying the same thing in different words can't be caught by a script: this relies on this step, and on reading everything through at checkups and recalibrations (`dev-docs/CHECKUP.md` Section 3). Change every hit in the same round, and end the new decision with "Also changed: …"; if there was nothing, write "Searched, nowhere else". When a rule change is to be shown to the owner first, check it beforehand as in "Check wording before showing it to the owner" in `dev-docs/MAINTENANCE.md` Section 5.
- **Volumes**: how long it gets before a new volume is set at kickoff (`dev-docs/MAINTENANCE.md` Section 4). When splitting, the old entries move unchanged into the earlier volume (kept in `dev-docs/`, with a number added to the file name), with their numbers unchanged; the new volume starts with a sentence pointing back to it; search all volumes together when looking up a number.

## 2. Entry format

One entry per line, added at the very end of Section 3; numbers go up by one each time, starting at 1.

```text
- **Decision number** year-month-day · What was decided. · Why. · Who decided (which file has the exact words). · Also changed: which file, which section ("Searched, nowhere else" if there was nothing). · Look again: when, at what (only for what might change).
```

## 3. Decisions

> Fill-in note: what was decided at kickoff is recorded here, starting with the first entry.
