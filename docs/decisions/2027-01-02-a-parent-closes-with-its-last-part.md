# A parent closes with its last part

- **Date:** 2027-01-02
- **Standing:** in force

## What we decided

A task that is split can stay open as the parent of its parts. The owner approves the plan for the whole and
accepts each part, but is not asked to accept the whole. The parent closes by itself when no part is open.

## Why

When a split task was always dropped, nothing held the overall plan or showed how far along the whole was.
A parent has nothing of its own to merge, and every part has been accepted, so a last acceptance would
decide nothing.

## What we ruled out

- **A final acceptance of the whole:** a third gate with nothing to merge behind it. The closing note repeats
  the checks for the whole as a reminder instead.
- **Always keeping the split task:** some parts have little to do with each other. Every split offers both
  choices, with a recommendation.
- **A stage or column for parents:** a parent sits in Building until it closes.
- **Parents inside parents:** if a part is split, its smaller parts take its place.
- **Gathering existing tasks under a new parent, or reopening a closed one:** a parent only comes from a
  split, and anything new is a task of its own.
- **Making a new Epic in Jira when the split task cannot become one:** the plan would be in two tickets.

## What follows from it

- What is written on the tickets says which task is a parent and which are its parts. GitHub's sub-issues
  and Jira's Epics only show it.
- The Brief gate has a second form: an approved Brief for the whole takes a parent straight to Building.
- A parent closes as Done if at least one part was finished, and as Dropped if none was.
- A task that waits for a parent is blocked until the parent closes.
- In Jira, a parent that is a bug can lose Jira's Bug type when it becomes an Epic. Its ticket still says that
  it is a bug.
