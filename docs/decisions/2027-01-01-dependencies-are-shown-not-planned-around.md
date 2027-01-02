# buildhand notices and shows dependencies but does not plan around them

- **Date:** 2027-01-01
- **Standing:** in force, except in two cases that come from a move: see 2027-01-01-setup-can-change-the-tracker.md

## What we decided

buildhand helps to find the dependencies between tasks, shows them, and does not build a task while it
is blocked. It does not decide the order of the work because of them. The owner does.

## Why

The order of the work is a product decision. The owner can only make it well if they can see what waits
for what, and if no task is released without them knowing.

## What we ruled out

- **Ordering the work automatically:** it would take the decision from the owner.
- **Raising the priority of a task that others wait for:** a priority says what the owner wants, and
  would no longer mean that. The priorities are shown side by side instead.
- **Dependency charts:** a list with what each task waits for answers the question.
- **Overriding a block:** if the link is true, the work would start too early. If it is wrong, the owner
  can have it removed.
- **GitHub's own dependency feature:** the links stay in the task's description, with everything else
  about it.

## What follows from it

- "What is next" lists ready tasks first, then every blocked task with what it waits for.
- Every link is added or removed only on the owner's word.
- A new way to drop or replace a task has to settle the tasks waiting for it first.
- buildhand never offers to remove a link as a way around a block. The one removal it
  offers is of an issue that is closed but still blocks, because it cannot tell whether someone trusted
  closed it.
