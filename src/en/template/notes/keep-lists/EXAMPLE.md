# EXAMPLE.md · Keep-list (example)

This file holds: what a keep-list looks like.

When to read: when opening a new task and creating its list.

To create a new one: following the example below, create a file in `notes/keep-lists/`, named after the task. Each item starts with a bold heading of a few words; after compaction, these headings are what gets read out. One page at most; what the rule files already say is not copied; write a pointer (`dev-docs/TASKS.md` Section 3).

```text
# Keep-list · (task name)

## Goal
- **What it achieves**: what this task is meant to achieve.
- **Waiting on now**: which step it is at, who it is waiting on, and for what.

## Rules the owner set for this task
- **(heading of a few words)**: the owner's exact words and the day they were said; one per line; only what applies to this task alone goes here.

## Not to be touched
- **(heading of a few words)**: files other tasks are in charge of, things the owner said not to touch, each with a sentence on why.

## Half-done work
- **(heading of a few words)**: one per line: how far it got, the next step, where the files it needs are.
```
