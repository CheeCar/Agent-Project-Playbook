# DESIGN_RULES.md · Design rules

This file holds: details on "there will be many" and on equality and respect; optional design rules.

When to read: when designing and writing code.

## 1. Assume there will be many

The overall sentence is in `AGENTS.md` 6.6; these are the details.

### 1.1 Ask first

- Before making anything where "each new one needs one more hand-written entry" (for example languages, kinds of products, supported file formats, lists in documents), first ask: does it still work with dozens or hundreds of them?
- Design for the worst case, "the user has used everything", not for "a typical user only uses two or three". Don't put it off with "we'll change it when there are more": first see when, according to the plan, there will be more.
- When designing interfaces, making mock-ups, and writing plans, think through the crowded cases for every list, menu, button, and line of text yourself, without waiting for the owner to raise them: many (dozens, hundreds); long (very long names, the longest translation, growing numbers); narrow (the smallest window, enlarged text, right-to-left text); used for a long time (does stuff keep piling up, is there a way for it to shrink by itself). Write what you thought of into the plan or mock-up, and draw the crowded look in the mock-up too.

### 1.2 Data in one place only

- A new one has its data added in one place only; values that change are also set in one place only. The places that use them in the interface, menus, documents, and tests are all generated from that one place or worked out by rules; no hand-written lists.

### 1.3 What is shown and written doesn't grow with the number

- **Lists**: lists that grow with the number show on screen only what is relevant to what is in front of you (for example which categories the selected item belongs to); the complete list goes in the place made for looking up everything. Lists and menus that can be opened show only the most important few rows (for example at most 5), with the rest folded into one row, "N more", which opens a complete, searchable list. Text that can't be opened (status lines, footnotes, credits) doesn't say "the first few plus N more": it reads as if it were the whole list, and it favors the ones listed first.
- **Colors and icons**: for anything that gives each item its own color, icon, or number, first ask whether they can still be told apart at dozens. Limited things like colors are used only to separate neighbors, and which one it is gets labeled on it in text; legends are written per kind, not per item.
- **Documents**: write the rule and the count, with a few examples at most; the complete list goes only on its own page.

### 1.4 Values passed in

- Values needed for tests and installs (for example accounts and sample files for tests) are passed in from outside; the code holds no list. Values passed in need a safeguard: don't use them if they are out of range; don't log values that would reveal private information.

### 1.5 Checks and tests

- The time taken by checks and tests that run regularly must not grow with the number of things (languages, platforms, devices, kinds of data…). First separate which steps are fixed and which run once more for each new one.
- Those that run once more for each new one don't run for every one, don't rely only on rotation (whichever comes round isn't necessarily the hardest), and don't follow a hand-written list. Each time, the program picks from the data: the hardest few (for example the longest list, the longest name or translation); one of each kind that has nothing to do with length (for example right-to-left text, text without spaces between words); the ones changed this time; the ones that failed recently.
- Picking by data often picks the same few every time, and the others never get a turn, so each time also add one more in a fixed rotation order: over one round, each gets one turn, and new ones go to the end of the order. That way a newly added one, or one that grew longer, gets picked automatically, and the number to run stays the same.
- This approach is used only for checks of the kind "same method, only the data differs" (for example layout); whether each one's own data is right is still checked for every one, with fast automatic checks.
- Tests that write files or store settings write them into a temporary folder the test creates for itself, and the test's own code deletes that folder when the run ends, even if the test fails; they don't write into places where files stay around (for example, where the system keeps settings: clearing only the contents leaves the empty files behind). Before such a test runs for the first time, count the files in the places it writes to; then run it twice in a row and count again; it passes only if there are no more than before. This is the test cleaning up after itself, not the agent deleting things by hand (for that, see `dev-docs/WORKFLOW.md` Section 3).

### 1.6 Look back when one becomes many

- When adding the second one (a second language, platform, currency, time zone…), search specifically for what was written when there was only one: defaults (whether it falls back to the first one when nothing is found), examples, limits (whether a limit added only for the first one has been applied to all), description text, code comments.
- Limits are tied to their reason (for example limited to the paid ones), not written by a list.

### 1.7 There will be fewer too

- When one is stopped or taken away, the others carry on; don't assume any one of them is always there. Every one that is added can be turned off on its own, without touching the others.

### 1.8 Don't build structures that hard-code things

- Build the first one as "one of many", not as a base that later ones patch on top of.
- Each one's things go in its own piece of data, with a single original; no second hand-copied version kept in line by tests.
- The differences between them are written as features in the data; the code knows only the features, not the names; don't write a separate set of states, settings, and sentences for one of them. Where separate code is really needed (for example for an unusual format), name it in the plan with the reason.

### 1.9 Common kinds of hard-coding

Use this list when looking; what is found and can't be changed this time goes into the to-do list (`dev-docs/TODO.md` Section 2).

1. Lists written in the code.
2. Branches that handle one of them specially.
3. Addresses, positions, and ranges written in the code (except the addresses that requests carrying keys go to, `AGENTS.md` 6.11).
4. Defaults from when there was only one.
5. Limits that will block adding things later.
6. Things that can't be turned off.
7. Names inside sentences to be translated.
8. Hand-copied versions in tests, tools, and documents.

### 1.10 Three lines of defense

Rules alone aren't enough; defend in three lines:

1. Before acting: the plan lists what is newly added this time (`dev-docs/WORKFLOW.md` Section 3).
2. Every test run: there is a rule test that only allows going down. Existing problems are kept as a list whose count may only go down; any new one fails the test.
3. Before handing out: self-check with the list in 1.9; for each new one added, count how many places actually had to change, compare with last time, and allow no more than last time; record the counts in that version's folder (`notes/versions/`), for comparing next time.

What tests can't stop (for example a piece of code put in the wrong place) is left to the first line and to having someone else review (if that is on, `dev-docs/TASKS.md` Section 6).

## 2. Equality and respect

The overall sentence is in `AGENTS.md` 6.7; these are the details.

- **Countries and regions**: don't target or single out any country or region, and don't present one as the cause of a problem. When the cause isn't clear, describe what is seen (for example can't connect, download failed), and give the same message for the same situation. Say "countries or regions", and think of people in disputed areas.
- **Don't assume the user uses a certain tool or setting**: don't write "if you have such-and-such software running"; just say what is seen and what can be done. System settings that every computer has can be named.
- **Languages**: use each language's own name; don't use flags for languages (a flag stands for a country, and a language is spoken in many places). Different written forms of the same language are told apart by script. A list of languages is not a ranking.
- **Addressing people**: say "you" directly; no gendered words, and when translating into languages with grammatical gender, use neutral forms too; no slang, jokes, or expressions that only one culture gets; no sweeping conclusions about any country, region, culture, or group of people, not even positive ones.
- **Examples**: places and names used in examples aren't disputed ones; when several places are listed together, they are of the same level.
- **Maps**: maps you draw yourself don't draw borders; borders and disputed places are left to the platform's own maps, or a widely used map service where there is none.
- **Wording**: no biased technical terms (master/slave, whitelist/blacklist, sanity check, and the like); use primary/replica, allowlist/blocklist, check; in other languages, pick words with the same meaning.
- **Accessibility and languages**: accessibility (colorblind-friendly, screen readers, text size, right-to-left text) is part of equality too. How far to go, and whether to do multiple languages, follow the switch table (`dev-docs/MAINTENANCE.md` 1.2); with an interface, important information is never told apart by color alone (it also has text, an icon, or a shape), whatever level the switch table sets.
- **Public descriptions**: for projects that will be public, add a short section to the README or design notes on how this rule is met.

## 3. Using outside services (optional: projects that use outside services)

> Fill-in note: if "Using outside services" is off in the switch table, delete the whole section.

- Which services are used, and which ones need the user's own key or account, is written in the table in `dev-docs/ARCHITECTURE.md` Section 3.
- **Real tests**: test every service that needs a key or account with a real key, not only by reading the code and recorded answers. Ask the owner before real tests; the key is real, and other data and accounts are real only where nothing else will do. The program uses the key itself; the people and scripts doing the test don't read or print the key, and don't touch the place where keys are stored. In addition, ask once with no key and once with a made-up fake key, to see how the service answers "no key" and "wrong key"; for the services the user has no key for, test only this second half.
- **Real tests use up quota too**: the instructions say how much of each service's quota this round will use (requests, logins, and the like), no more than the program's normal pace. The half with real keys is sent by the program itself, still governed by the program's own limits on counts; the half probing with a fake key stays away from addresses that use up quota or can lock the account (for example the login address).
- **How calls are designed**: in reviews and audits, check them as one kind, looking at five things:
  1. Can it tell "key broken", "quota used up", and "service temporarily failing" apart: read the body of the answer, not just the status code; error formats aren't necessarily the same as success ones.
  2. After an error, does it keep retrying or logging in again and again; this matters even more where there are daily limits.
  3. Is the service's raw answer written to the log with the keys removed; do this from the start.
  4. Do requests carrying keys follow redirects to other servers.
  5. Where are the keys stored.
- **Where they are sent**: follow `AGENTS.md` 6.11; check it in reviews together with the five above.
- **Regular look**: the table of dated items (`dev-docs/MAINTENANCE.md` Section 6) has a "regular look" row. Each time, check whether these services' documentation and terms have changed (addresses, parameters, limits on counts, requirements on how data is used), then test each one for real once; write the results as one file in `notes/research/`, with the date in the file name. Changed documentation doesn't mean a changed interface; only a real test tells: those that pass aren't changed for now; those that fail go into the plan.

### 3.1 When there are many (optional: projects with many such services)

> Fill-in note: if "Many outside services" is off in the switch table, delete this subsection.

- At first each one can be written separately. Set a number first and put it in the to-do list; when it is reached, first change to one table plus one shared way of doing things, then add new ones.
- One row per service in the table: how the key is carried, how to log in, which answers mean key broken, quota used up, temporary failure, what the limits on counts are. The shared way handles: telling causes apart, not retrying endlessly, raw answers into the log, not following redirects. From then on, adding a service is adding a row, with no new logic; services with the same interface share a row.

### 3.2 How to test when there are many (optional: projects with many such services)

> Fill-in note: if "Testing many outside services" is off in the switch table, delete this subsection.

- Follow 1.5. Keep a set of recorded answers for each service (normal, key broken, quota used up, temporary failure; with no keys in them), run every time; the shared way is tested only once.
- Real tests use the same instructions, with one row added per service. When there are many, test one of the services sharing an interface each time and rotate the rest; those that failed recently are tested every time.

## 4. Same thing shown in several places (optional: projects that show the same thing in several places)

> Fill-in note: if "Same thing shown in several places" is off in the switch table, delete the whole section.

- This project's places: `<places it is shown>`
- When one place changes, change the others in the same change.
- The number shown to users is the very number used in calculations; no separate one is kept for calculating.
- Those that can't keep up (for example screenshots in the documentation) go onto the to-do list (`dev-docs/TODO.md` Section 2), marked "before release".
- When a separate copy has to be made (for example a printed manual), first explain to the owner that it will have to be changed along with the rest every time, then decide.

## 5. Layout check (optional: projects with a user interface)

> Fill-in note: if "Layout check" is off in the switch table, delete the whole section.

- No language, large text size, narrow window, or right-to-left text may squeeze the layout out of shape.
- What to look at is picked as in 1.5: the longest translation, right-to-left, what changed this time, what failed recently, plus one more in rotation; not every one.

## 6. Failure states must expire (optional: projects with a user interface that also use outside services)

> Fill-in note: if "Failure states must expire" is off in the switch table, delete the whole section.

- Temporary states such as download failed, refused, or server error are shown only while they still apply: updated on the next try, and forgotten when no longer needed (for example when that service is no longer used, or hasn't been tried for a while); they can't stay shown for good.
- The states of the same thing shown in several places must match; where they differ because of a passing failure, say why in that place.
