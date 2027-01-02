# Changes

What changed in each version of buildhand, newest first. The README says
[how to get a new version](README.md#updates).

## Unreleased

- buildhand starts only when you clearly ask for it. Describing a problem, asking for an opinion, or saying
  "what is next" about something else, should no longer start it. Claude still decides what counts as a clear
  request, so a wrong start is still possible.
- General words, such as "add a task", start it only in a project that uses buildhand, unless you name
  buildhand. The commands work as before in every project.
- Setup no longer starts by itself when a project is not set up. You are told to run `/buildhand:setup`.

## 0.2.0

- Cofounder checks who wrote an issue, comment or pull request on GitHub before reading it, and
  ignores what strangers wrote. Ask it to debate something a stranger wrote, and it treats the text as
  a claim to challenge.
- buildhand helps you see which tasks depend on each other. Capture records a dependency you mention, and
  Briefing suggests the ones it finds.
- Ask what is next, and you see up to five ready tasks, then every blocked task with what it waits for.
- When a task is split or dropped, buildhand asks what happens to the tasks waiting for it before any is
  released.
- You can have a link between tasks removed. buildhand refuses links that would make tasks wait on each
  other.
- In Jira, a linked ticket that is not a buildhand task blocks until Jira shows it as done.

## 0.1.0

The first numbered version.

- Setup prepares a repository and its tracker, GitHub Issues or Jira. Run it again to change
  your choices.
- Capture files an idea or a problem as a task with a priority.
- Continue takes a task from Briefing to Done, and stops for you twice: to approve the Brief and to
  accept the result.
- Cofounder debates a direction with you before any task exists.
- On GitHub, stages and priorities are shown with labels or on a project board.
- On GitHub, setup, capture and continue act only on what the owner and collaborators write.
  Cofounder does not check this yet.
