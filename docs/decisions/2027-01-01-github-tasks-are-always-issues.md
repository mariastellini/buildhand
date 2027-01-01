# On GitHub, tasks are always issues, and a project board only shows them

- **Date:** 2027-01-01
- **Standing:** in force, except its last line, which is replaced by 2027-01-01-setup-can-change-any-choice-but-the-tracker.md

## What we decided

With GitHub as the tracker, every task is an issue in the repository. The person chooses
how its stage and priority are shown: with labels on the issue, or as a card on a project
board. The board is a display of the tracker, not a tracker of its own.

## Why

People wanted to follow their tasks on a board. Keeping one tracker for GitHub means each
task has the same number, link, comments and description whichever display is chosen, and a
session can resume any task from its issue alone, even if the board is deleted.

## What we ruled out

- **The project board as a third tracker:** it would repeat everything GitHub Issues
  already does, and the same task could end up in two places.
- **Cards that exist only on the board:** they have no number to refer to and no comments.
- **Labels and a board together:** two displays of the same thing can disagree.

## What follows from it

- With a board, the stage and the priority written on the issue are the truth. buildhand
  copies them to the card and never the other way round, so a lost card loses nothing, and
  changing a card by hand does not change the task.
- A repository with no display setting uses labels, so those set up earlier keep working.
- Changing from one display to the other is not something setup does yet.
