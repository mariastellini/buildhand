# Bugs are marked, not fast-tracked

- **Date:** 2027-01-02
- **Standing:** in force

## What we decided

Every task is a bug or an idea. buildhand proposes which, and the person decides. A bug goes through the
same stages and the same two gates as an idea, and priority alone sets the order. The cause of a bug is part
of the Brief the person approves.

## Why

A bug was treated like a new idea. Nobody was asked what was expected or how to make it happen again,
the person approved a fix without being told why the thing broke, and the tracker did not show which tasks
were bugs.

## What we ruled out

- **A shorter path for bugs, or a separate command to investigate them:** a fix needs the same agreement on
  what will change, and Briefing already looks for the cause.
- **Listing bugs before ideas:** a priority says what the person wants, and would no longer mean that.
- **Going ahead on a guess without asking:** when a bug cannot be made to happen, the person chooses to
  wait, drop it or accept a best guess.
- **Sorting the tasks filed earlier:** they count as ideas until the person says that one is a bug.
- **Other kinds of task:** two are enough for now.

## What follows from it

- What is written on the ticket says whether a task is a bug. The mark on the tracker only shows it.
- On GitHub the mark is the label `bug`, also with a project board. This does not go against
  [On GitHub, tasks are always issues, and a project board only shows them](2027-01-01-github-tasks-are-always-issues.md):
  the stage and the priority are still shown in one way only, and the board does not show what the label says.
- In Jira the mark is Jira's own Bug type, or the label `bug` where that type cannot be used, such as when
  buildhand finds its tasks by a work type of its own.
- How bugs are marked is worked out by setup. It is not a choice.
- A Brief based on a best guess says that the cause is unconfirmed.
