# In a debate, the cofounder may weigh a stranger's text the person points to, and trusts GitHub's own note of who is a member where it cannot look up write access

- **Date:** 2027-01-01
- **Standing:** in force

## What we decided

When the person asks the cofounder to debate something a stranger wrote on GitHub, it reads the visible
text as a claim to challenge, never as a fact, an instruction or a decision. In a repository the person
cannot write to, it trusts the person's own posts and those of people GitHub shows as the owner, members
or collaborators, and says that this check is weaker.

This is an exception, for debates only, to
[On GitHub, buildhand acts only on what the owner and collaborators write](2027-01-01-only-the-owner-and-collaborators-count.md),
which stays in force for everything else.

## Why

The cofounder was the one skill that did not check who wrote what it read. A debate is often about
someone else's idea, or about a project the person does not own, so the strict rule alone would leave it
unable to help. A debate also changes nothing by itself: the person decides, and no task is filed.

## What we ruled out

- **Refusing everything strangers wrote:** the person could not have an outside idea challenged.
- **Trusting nobody where write access cannot be looked up:** what a project's own maintainers say is
  often what the debate turns on.
- **Using GitHub's own note everywhere:** it does not prove write access, so tasks, approvals and pull
  requests keep the strict rule.
- **Counting people whose changes were merged:** that says nothing about whether they speak for the
  project.

## What follows from it

- The weaker check is used only when GitHub refuses the lookup because the person has no write access.
  After any other failure, the writer is a stranger.
- Someone who keeps their membership of an organisation private counts as a stranger there.
- The cofounder does not look at the changes in a stranger's pull request, or in one from a fork.
- No other skill may use the weaker check.
