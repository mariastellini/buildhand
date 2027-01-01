# buildhand is public, its tasks included, and only collaborators open pull requests

- **Date:** 2027-01-01
- **Standing:** in force

## What we decided

buildhand's repository is public, and with it every task, Brief, pull request and acceptance record,
and the full history. Anyone with a GitHub account can open an issue. Only collaborators can open
pull requests. The owner gives a separate yes at the moment the repository is made public.

## Why

The people buildhand is meant for could not see or install it. The tasks show how it is built and
why, so they are published as they are. Ideas from outside are useful, but a change to the code has
to start from a Brief the owner approved.

## What we ruled out

- **Publishing the code and keeping the tasks private:** the tasks would have to move, and the
  reasons for each change would be lost to readers.
- **Rewriting the history to remove personal details:** the owner accepts that it is read as it is.
- **Pull requests from anyone:** buildhand never builds on or merges a stranger's pull request, so people
  would do work for nothing.
- **A discussion area, or detailed rules for which ideas are accepted:** issues are enough for now.

## What follows from it

- Everything written on a task, in a pull request or in a commit can be read by anyone. Keep private
  information out of them.
- Issues from strangers are not tasks. The owner files a new task for an idea they take up, as
  2027-01-01-only-the-owner-and-collaborators-count.md says.
- Security problems are reported privately through GitHub.
- The base branch is protected from accidental changes once the repository is public. The protection must not ask for an approving review, because a
  single owner could then not merge.
