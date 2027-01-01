# Setup can change any choice except the tracker, and open tasks follow the change

- **Date:** 2027-01-01
- **Standing:** in force, except that where tasks are kept can now be changed, and finished and dropped tasks can come along then: see 2027-01-01-setup-can-change-the-tracker.md
- **Replaces:** only the last line of 2027-01-01-github-tasks-are-always-issues.md, which said
  that setup does not change from one display to the other. The rest of it stands.

## What we decided

Running setup again goes through every choice with the current answer filled in, and the person
keeps or changes each one. When a change affects how tasks are shown or found, setup brings every
open task along, with the same stage and priority. Where tasks are kept cannot be changed this
way: not the tracker, nor its repository or Jira project.

## Why

People were held to what they picked the first time, before they knew how they would work. The
stage and priority can be written on the ticket itself, so a task can be shown another way
without losing anything.

## What we ruled out

- **Changing the setting and leaving the tasks:** open tasks would have no stage or priority that
  buildhand can find.
- **Moving finished and dropped tasks too:** many changes to tickets nobody is working on.
- **Letting work go on during an unfinished change:** some tasks would be shown one way and some
  the other, and new ones could be lost between the two.
- **Undoing an unfinished change automatically:** finishing it is the same work, and simpler to
  explain.

## What follows from it

- On GitHub, tasks are still issues, and labels and a board are still never used together once a
  change is finished.
- A change that stops part-way is recorded in the settings. Until setup is run again and finishes
  it, no task can be filed or continued.
- Finished and dropped tasks keep the labels, card or marker they had, with one exception: when a
  board is left behind, the person decides whether buildhand's cards come off it, and those of
  finished and dropped tasks are included. Other cards and the board itself are never removed.
- A new choice in setup must also be added to the choices that can be changed.
