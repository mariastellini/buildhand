# Work on this project is carried by buildhand, with two decisions per task

- **Date:** <YYYY-MM-DD>
- **Standing:** in force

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

- Nothing is merged without the owner's explicit acceptance. The one exception is the files that buildhand's setup
  wrote: they belong to no task, and are merged on the owner's one yes.
- A change to the settings of an outside tool is live at once, so the owner is also asked before each one.
- Ideas are captured as tasks first, even small ones.
- The settings for this live in `docs/buildhand.md`.
