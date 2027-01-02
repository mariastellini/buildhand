# A release needs one yes and takes everything accepted

- **Date:** 2027-01-02
- **Standing:** in force
- **Replaces:** only for releases, the separate yes for each outside change in
  2027-01-02-outside-changes-need-their-own-yes.md, and the part of 2027-01-01-work-is-carried-by-buildhand.md that
  says every change starts as a task and is accepted before it is merged

## What we decided

A release takes everything accepted since the last one. The owner sees what goes out, how and to whom, and says yes
once. That yes covers every step that was shown, in outside tools too, and any file change the release itself needs,
such as a new version number. Nothing is released without it.

## Why

Accepting a change does not bring it to the people who use the project. The steps of a release are the same each time
and were confirmed when the project was set up, so asking before each one adds work and no safety. What matters is
what goes out, and the owner sees that first.

## What we ruled out

- **Choosing which accepted changes go out:** they are built on top of each other, and a selection was never tried
  together.
- **Releasing by itself, on a schedule or as part of accepting:** the owner decides when people get something.
- **Trying a failed release again without being asked:** part of it may be live, so the owner chooses.
- **Undoing a release:** left out for now.

## What follows from it

- A step that was not shown is not covered: buildhand stops and shows it first.
- Anything else that was merged goes out as well, so it is in the list.
- If something is merged between the list and the release, buildhand shows the new list and asks again.
- Nothing is released while the project's automated checks are failing.
- An unfinished release is recorded in the repository on GitHub, so the next one starts by saying so.
- A task's outside changes still need a yes each.
