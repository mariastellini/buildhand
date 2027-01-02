# Setup can change the tracker, and tasks move with it

- **Date:** 2027-01-01
- **Standing:** in force
- **Replaces:** the part of 2027-01-01-setup-can-change-any-choice-but-the-tracker.md that says where
  tasks are kept cannot be changed. The rest stands. Also, for the two cases below, the parts of
  2027-01-01-dependencies-are-shown-not-planned-around.md about when a link is removed.

## What we decided

Running setup again can move a project's tasks from GitHub Issues to Jira, from Jira to GitHub Issues, or
from one Jira project to another. Every open task gets a new ticket there, and its original is closed with a
link to it. Finished and dropped tasks stay where they are, unchanged. If the old tracker cannot be reached,
the person can switch to the new one without the old tasks.

## Why

A team that starts using Jira, or stops, had no way to take its tasks along. Everything that matters
about a task is on its ticket, so it can be written on a new one and carried on from there.

## What we ruled out

- **Keeping two trackers in step:** they would disagree sooner or later, and a task has to be in one
  place.
- **Bringing finished and dropped tasks along:** many new tickets for work nobody is doing. Their history
  stays in the old tracker, and setup says so before the move.
- **Leaving the originals open:** the same task would seem to be waiting in two places.
- **Copying comments:** they would appear under the wrong person's name. Those that matter are added to the
  description, and the rest are one click away.
- **Moving to another GitHub repository:** tasks stay with the code they are about.
- **Reopening the originals when moving back:** they are out of date by then. New tickets are made again.

## What follows from it

- A task's key changes when it moves. Its branch and pull request stay, so the ticket names the branch.
- Nothing old is closed until every new ticket has been checked and the settings name the new place.
- A move that stops part-way is recorded in the settings with the old and new keys. Until setup is run
  again and finishes it, no task can be filed or continued.
- On GitHub the task marker can be a label other than `buildhand`, when the repository already holds
  another project's tasks.
- Two cases add to the decision on dependencies. When tasks already in the new place wait for a task that
  moves, one yes to the move covers replacing those links. And when a ticket that stayed behind cannot be
  looked up, buildhand asks, and takes the link out if the owner says that ticket is finished.
- If the old tracker is shut down, the history of finished and dropped tasks goes with it.
- Copying Jira tasks to a public repository needs a separate, clear yes, because anyone can read them.
