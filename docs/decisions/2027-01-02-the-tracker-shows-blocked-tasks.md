# The tracker shows which tasks are blocked, and the links stay the truth

- **Date:** 2027-01-02
- **Standing:** in force

## What we decided

A blocked task carries a mark on the tracker: a "blocked" label on GitHub, with labels or a board, and
the flag in Jira. The mark only displays the links between tasks. buildhand brings it into step whenever
it changes a link, finishes or drops a task, or reads the open tasks. It never clears a Jira flag that it
did not set.

## Why

People plan from the board, where a blocked task looked like any other. They found out that it was
waiting only when they asked buildhand.

## What we ruled out

- **Something running in the background:** it would have to be set up and looked after in every
  repository. The mark can be wrong until buildhand next looks.
- **Letting the mark decide:** a label or flag added by hand would block a task without saying what it
  waits for.
- **A column for blocked tasks:** a task is blocked at some stage, and the column shows the stage.
- **Naming the blocking task in the mark:** the ticket already says it.
- **Clearing every flag in Jira:** people use the flag for their own reasons.

## What follows from it

- With a board, buildhand uses `blocked` besides its marker and the label `bug`.
  2027-01-01-github-tasks-are-always-issues.md and
  2027-01-01-setup-can-change-any-choice-but-the-tracker.md rule out labels and a board together. Both
  still stand for the stage and the priority, which this label does not show. The second also says that
  finished tasks keep their labels: that does not cover `blocked`, which comes off.
- In Jira, the ticket records that buildhand set the flag. Without that record, the flag stays.
- Any new way to change a link, or to finish, drop or move a task, has to bring the mark along.
- A mark that cannot be set never stops the work.
