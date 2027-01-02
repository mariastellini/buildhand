# Work on this project is carried by buildhand, with two decisions per task

- **Date:** 2027-01-01
- **Standing:** in force, except that outside changes need a yes each and are not merged: see 2027-01-02-outside-changes-need-their-own-yes.md; and except that the files setup writes are merged on one yes, without a task: see 2027-01-02-setups-files-are-merged-on-one-yes.md

## What we decided

Every change to this repository starts as a task on the tracker and is carried by
buildhand. The owner decides twice for each task: they approve the Brief before anything
is built, and they accept the result before it is merged.

## Why

The owner wants to decide what is built and whether it is right, without running the
engineering process by hand. Keeping each task's Brief and acceptance on its ticket means
any session can resume any task, and there is a record of why each change was made.

## What we ruled out

- **Changing the code directly in conversation:** fast, but leaves no record of what was
  agreed and no point at which the owner confirms the result.
- **Approving every technical step:** more control, but it asks the owner to judge
  engineering choices, which is the work they want to hand over.

## What follows from it

- Nothing is merged without the owner's explicit acceptance.
- Ideas are captured as tasks first, even small ones.
- The settings for this live in `docs/buildhand.md`.
