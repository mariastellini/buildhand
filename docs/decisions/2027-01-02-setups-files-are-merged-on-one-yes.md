# Setup's files are merged on one yes, and a build waits for them

- **Date:** 2027-01-02
- **Standing:** in force
- **Replaces:** only the part of 2027-01-01-work-is-carried-by-buildhand.md that says every change starts as a task
  and is accepted before it is merged, and only for the files setup writes

## What we decided

When setup has written its files, buildhand offers to merge them, and one yes covers everything up to merged. No
build starts while any of them is not merged. Filing and briefing tasks do not wait.

## Why

A build starts from the merged version of the project on GitHub. Without setup's files there, it ran without
buildhand's settings and nobody was told, or in a brand-new project could not start. The files belong to no task,
so there is no Brief to approve and no result to accept. The owner agreed to each when it was written.

## What we ruled out

- **Only a warning:** the first build would still go wrong for anyone who missed it.
- **Building from the owner's own folder:** it would mix unfinished work into the change.
- **A task for the files:** no task can be built before they are merged.
- **Merging everything in the folder:** the owner's unfinished work is theirs to publish.
- **Several questions on the way:** each asks the owner to judge a technical step.

## What follows from it

- There is one merge without an acceptance, and in a brand-new project one version without a pull request.
- Failed checks and the repository's own rules still stop the merge, and then builds wait.
- Because a failed check would hold up every build, the test workflow setup writes passes while there is no test
  command. The command goes in as soon as one is known.
- A project with no automated checks for this pull request is merged without one, and the owner is told.
- Settings changed after the files are merged are not covered.
