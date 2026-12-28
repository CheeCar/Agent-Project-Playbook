# Example · A small expense-sheet project, three weeks after kickoff

This is an example, not a rule, and it isn't copied into projects. The project, dates, and numbers are fictional; the format follows this version's template and updates whenever the template changes. It lives in the repository only and isn't included in the zip files.

**The project**: the owner keeps track of spending in a sheet each month and has asked the agent to plot this year's monthly spending as a bar chart. It's the same project as the compaction example in "What it looks like in use" on the home page: after that compaction, the agent carried on in the same conversation and drew July's sketch; later, when there were signs that the conversation was getting too long, the agent said so and, once the owner agreed, handed off to a new one.

**Now**: three weeks after kickoff. January through July are charted, and the owner has approved all seven; the owner hasn't finished entering August's expenses yet. The charting task has been handed off once and is now "Monthly chart #2".

Below are the four files at this point. Only the populated sections are shown; opening lines that match the template are omitted.

1. `dev-docs/STATUS.md`: where things stand.
2. One decision in `dev-docs/DECISIONS.md`.
3. The task's handoff file: the one #1 handed to #2, moved into `notes/archive/` after #2 took over.
4. This task's keep-list: #1 and #2 have used the same one throughout.

## 1. dev-docs/STATUS.md

```text
# STATUS.md · Where things stand

(Opening lines that match the template are omitted.)

Changes built up: 3 (since the last full verification, `dev-docs/WORKFLOW.md` Section 4).

## 1. Now

- Monthly chart: January through July are charted, and the owner has approved all seven; August is on hold until the owner finishes entering the expenses (task "Monthly chart #2"). [2030-09-08]
- First review not done yet: when and what, see `dev-docs/WORKFLOW.md` Section 10. When it is done, change this line to "First review done" plus the date, and log a line in the dev log too.

## 2. In progress

- Task "Monthly chart #2": drawing August; keep-list `notes/keep-lists/monthly-chart.md`. [2030-09-08]

## 3. Waiting

- Things waiting for the owner to decide: registered only in `notes/PENDING.md`, not written again here.
- Owner finishing August entries: on September 6, the owner said they would finish this weekend. [2030-09-06]

## 4. Tidy-up reminders

- Last checkup: none yet. The latest counts are saved in `notes/checkups/`, to compare at the next checkup.
- Over a limit or needing tidying, waiting for the owner's choice or already chosen: none.
```

## 2. One decision in dev-docs/DECISIONS.md

The first two were decided at kickoff (where to store saved copies and which tool to use for charts); only decision 3 is shown here.

```text
- **Decision 3** 2030-08-20 · The monthly chart is a bar chart, one bar per month; this year only; show the owner a sketch first and create the final chart after approval. · Why: the owner wants to see at a glance which month had the highest spending; earlier years were recorded differently and would need tidying first. · Decided by the owner (exact words in `notes/keep-lists/monthly-chart.md`, "Rules the owner set for this task"). · Also changed: `dev-docs/STATUS.md` Section 1. · Look again: when the owner wants to chart earlier years.
```

## 3. notes/archive/monthly-chart-handoff-1.md

```text
# Handoff file · Monthly chart #1 to #2 (2030-09-03)

## Keep-list (copied from the file as of 2030-09-03)

# Keep-list · Monthly chart

## Goal
- **What it achieves**: plot this year's monthly spending from the expense sheet as a bar chart, so the owner can see at a glance which month had the highest spending.
- **Waiting on now**: the sketch for July was shown to the owner on September 3; waiting for the owner's answer.

## Rules the owner set for this task
- **This year only**: August 20: "Leave the earlier years for now; they were recorded differently."
- **Bar chart**: August 20: "Bars are fine, one per month."
- **Sketch first**: August 20: "Show me a sketch first; draw the final one after I say OK."

## Not to be touched
- **The existing entries**: read-only, never modified; if an entry looks wrong, flag it for the owner to fix (the owner maintains the records, and an accidental edit can't be undone).
- **The other tabs**: must not be read or modified (the owner uses them for other purposes).

## Half-done work
- **Progress**: January through June charted and approved by the owner; July sketch completed.
- **July's entries**: the two discrepancies were fixed by the owner on September 2.

## Details of the half-done work

- The two July discrepancies: the July 3 entry was 38 in the sheet vs. 83 on the receipt (the owner updated it to 83); the July 19 entry was logged twice (the owner deleted the duplicate row). [checked: compared with the sheet on September 3]
- The owner deleted that row on September 2. If anything else in the sheet ever needs deleting, list it for the owner first, as before. [checked: conversation record]
- The charts are in `charts/`, one per month, named by year and month, for example `2030-07.png`. [checked]
- The owner is still entering August's expenses; on September 2, the owner said: "The start of the month is busy; I'll fill it in in a few days." No specific date was set. [checked: conversation record]
- Next step: wait for the owner to review the July sketch, then create the final chart once approved; August is on hold until all entries are in. [my judgment]
```

## 4. notes/keep-lists/monthly-chart.md

```text
# Keep-list · Monthly chart

## Goal
- **What it achieves**: plot this year's monthly spending from the expense sheet as a bar chart, so the owner can see at a glance which month had the highest spending.
- **Waiting on now**: January through July are charted and approved by the owner; waiting for the owner to finish entering August's expenses before charting it.

## Rules the owner set for this task
- **This year only**: August 20: "Leave the earlier years for now; they were recorded differently."
- **Bar chart**: August 20: "Bars are fine, one per month."
- **Sketch first**: August 20: "Show me a sketch first; draw the final one after I say OK."

## Not to be touched
- **The existing entries**: read-only, never modified; if an entry looks wrong, flag it for the owner to fix (the owner maintains the records, and an accidental edit can't be undone).
- **The other tabs**: must not be read or modified (the owner uses them for other purposes).

## Half-done work
- **Progress**: the charts for January through July are in `charts/`, one per month; August hasn't been charted yet.
- **August's entries**: on September 6, the owner said they would finish this weekend; once they are in, check for any discrepancies before charting.
```
