# A task can end without a pull request, and each outside change needs its own yes

- **Date:** 2027-01-02
- **Standing:** in force, except for releases, where one yes covers every step: see 2027-01-02-a-release-needs-one-yes-and-takes-everything-accepted.md
- **Replaces:** only the part of 2027-01-01-work-is-carried-by-buildhand.md that says the owner decides twice
  for each task, and only for outside changes

## What we decided

A task that changes only the settings of an outside tool goes through the same stages and the same two gates
as any other, and closes without a pull request. Besides the two gates, buildhand asks for a yes before each
single change.

## Why

Such tasks could not be carried, because every task had to end in a merge. In an outside tool there is no
merge: a change is live the moment it is made, before the owner has accepted anything. So the owner is asked
at that moment.

## What we ruled out

- **One yes for all the changes, or only the approved Brief:** a setting can have changed since, and the owner
  would not see what is being replaced.
- **Carrying on after a change fails or is refused:** the changes may depend on each other, so the owner chooses.
- **Files and outside settings in one task:** one half could be live while the other waits to be merged. Such a
  task is split.
- **Changing what buildhand itself relies on:** the settings and the open tasks would no
  longer match it. Setup changes which columns, labels and so on buildhand uses, and updates the open tasks. A
  rename is made by the owner in the tool, and setup run after it.
- **Proof on the ticket:** it can show private things, and the ticket may be readable by anyone.
- **A new stage or kind of task:** the list of outside changes in the approved Brief is enough to tell.

## What follows from it

- There are still only two gates. The questions in between come only with outside changes.
- The ticket says of each change whether it is live, so a later session never makes it twice.
- Nothing is undone without a yes, also when a task is dropped. What is left in place is written down.
- A private old value is not written on the ticket, so a later session cannot put it back by itself.
