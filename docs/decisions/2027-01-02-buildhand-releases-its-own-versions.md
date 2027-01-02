# buildhand releases its own versions with its own command

- **Date:** 2027-01-02
- **Standing:** in force

## What we decided

A new version of buildhand goes out with `/buildhand:release`. It no longer needs a task of its own. The owner's
explicit word is still needed: one yes, which also covers raising the version number.

## Why

Each version took a task, a Brief and an acceptance for the same small change to three files. The owner decides only
one thing there: whether the waiting changes go out now.

## What we ruled out

- **Keeping a task for each version:** more steps, and nothing more to decide.
- **Raising the number with each accepted change:** it takes the choice of when to release away from the owner.

## What follows from it

- The steps are in this project's settings, and have to stay right there.
- 2027-01-01-numbered-versions-released-by-the-owner.md stays in force: when a version goes out is the owner's choice.
- The first version that contains the command is still released by a task, because the installed buildhand does not have
  it yet.
