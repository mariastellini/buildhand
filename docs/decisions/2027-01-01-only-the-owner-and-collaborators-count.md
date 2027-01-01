# On GitHub, buildhand acts only on what the owner and collaborators write

- **Date:** 2027-01-01
- **Standing:** in force

## What we decided

On GitHub, buildhand acts only on issues, comments and pull requests written by the owner or a
collaborator: someone the owner has given write access to the repository. Everyone else is a
stranger, including automated accounts. A stranger's idea becomes a task only as a new issue of the
owner's own.

## Why

Anyone can write on a public repository. Without this, a stranger could post something that
buildhand takes as its own notes, as an approval or as instructions. Strangers' ideas are still
welcome, so they can open issues and comment as before.

## What we ruled out

- **Working directly in a stranger's issue:** whoever opened an issue can change its text at any
  time, also after the Brief is approved.
- **Trusting an issue because it has buildhand's label:** the label says nothing about who can
  change the text.
- **A list of trusted people in the settings:** GitHub already knows who has write access, and a
  second list would go out of date.
- **GitHub's own note of how an author relates to the repository:** it does not prove write access.
- **Hiding, answering or closing what strangers post:** that stays with the owner.

## What follows from it

- buildhand looks up who wrote something before it reads the text. If it cannot find out, it treats
  the writer as a stranger and says so.
- A task whose author loses write access stops being a task. It can be filed again as a new one.
- A collaborator's comment is taken into account but is never an approval. If it would change an
  approved Brief, buildhand stops and asks the person. This is a blocker, not a third gate.
- A pull request from a fork, someone's separate copy of the repository, is not used, whoever opened it, because people without write access
  to this repository can add to a fork.
- Any new place that reads from GitHub has to make the same check.
- Jira tickets are not checked, because a Jira project is normally limited to people who were given
  access. The pull requests of those tasks are on GitHub, and are checked.
