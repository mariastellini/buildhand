# buildhand has numbered versions, released only when the owner says so

- **Date:** 2027-01-01
- **Standing:** in force

## What we decided

buildhand has a version number, starting at 0.1.0, and a list of what changed in each version. People
who have installed it get changes only when a new version is released, and a version is released only
when the owner says so.

## Why

Until now an update brought every merged change. That was never recorded as a decision; this replaces
it. With buildhand open to everyone, people need to know what they have and what an update brings.
Accepting a change and giving it to everyone are separate choices.

## What we ruled out

- **Following every merged change:** people would get half of a larger piece of work, with nothing
  to say what is new.
- **A new version with every merge:** it takes the choice of when to release away from the owner.

## What follows from it

- The number is in the plugin's manifest. Claude Code gives people a new copy only when that number
  changes, so a merged change reaches nobody who has buildhand, the owner included, until then.
- To release: on the owner's word, raise the number in the manifest and the README, and name the
  waiting changes in `CHANGELOG.md` after it. The tests check that the three agree.
- A merged change that people would notice is added to `CHANGELOG.md` under `## Unreleased`. It does
  not raise the number.
- Someone who installs buildhand for the first time gets the base branch as it is then, which can
  include changes not yet released, under the last version's number.
