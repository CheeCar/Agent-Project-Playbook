# DECISIONS.md · Decision log

This file holds: what was decided and why, append only.

When to read: before making a trade-off; when something is decided; when looking for why it was decided that way.

## 1. How to record

- **Check before making a trade-off**: what has been decided isn't discussed again, and what has been dropped isn't proposed again, unless the owner brings it up.
- **Append only**: an existing entry is never rewritten or deleted. To overturn, change, or add to one, append a new entry at the end, saying "overturns decision N", "changes decision N", or "adds to decision N", and why. After finding an entry, search again with its number to see whether later entries have touched it.
- **Only what the owner has agreed to**: the agent's own understanding, suggestions, and guesses don't go in. Ask first; only the part the owner agreed to goes in; what wasn't agreed is written in that matter's plan, marked "suggestion" or "guess".
- **Record a matter once it is settled, one entry per matter**: don't append while it is still being discussed; when the owner says "remember", or the matter reaches a stopping point, merge it into one entry. What gets decided during the discussion goes straight into that matter's own file, as in `AGENTS.md` Section 4.
- **Four things per entry**: what was decided; why; on which day and by whom; which places were changed along with it. The time of day isn't written, and the owner's exact words aren't copied in; they are kept in that matter's own file, and the file name goes here. If the reason wasn't kept, write "reason not recorded"; don't make one up. For what might change later, add half a sentence: when to look at it again. Each entry stays within the limit (`dev-docs/MAINTENANCE.md` Section 4).
- **Not recorded**: the order and steps of a plan (written in that matter's plan; here only which plan is followed); a permission for one time only (recorded in that time's result).
- **Whoever changes a rule file records it**: append an entry in the same change; don't leave it for another task to fill in.
- **Volumes**: how long it gets before a new volume is set at kickoff (`dev-docs/MAINTENANCE.md` Section 4). When splitting, the old entries move unchanged into the earlier volume, with their numbers unchanged; the new volume starts with a sentence pointing back to it; search all volumes together when looking up a number.

## 2. Entry format

One entry per line, added at the very end of Section 3; numbers continue from the previous entry, starting at 1.

```text
- **Decision number** year-month-day · What was decided. · Why. · Who decided (which file has the exact words). · Also changed: which file, which section ("Searched, nowhere else" if there was nothing). · Look again: when, at what (only for what might change).
```

## 3. Decisions

> Fill-in note: what was decided at kickoff is recorded here, starting with the first entry.
