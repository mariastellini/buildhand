# buildhand

You make the product decisions. buildhand does the engineering process.

buildhand is a Claude Code plugin for product managers and semi-technical builders. It
carries one task at a time from an idea to a merged change, and stops for you only twice:

1. **The Brief.** buildhand asks you questions until it can write down what will be built
   and what will not. You approve it.
2. **Acceptance.** buildhand shows you evidence that the work does what the Brief said,
   and offers to walk you through trying it. You accept it, and buildhand merges.

Everything in between (building, testing, checking its own work) runs without you. You are
never asked to approve a technical decision.

## The three commands

| Command | What it does |
|---|---|
| `/buildhand:setup` | Prepares a repository and a Jira project. Run it first; run it again any time. |
| `/buildhand:capture` | Files an idea or a problem as a task with a priority. |
| `/buildhand:continue KEY-12` | Takes a task forward to the next decision that is yours. |

## How a task moves

| Stage | Meaning | Whose move |
|---|---|---|
| Captured | Filed with a priority | Nobody yet |
| Briefing | buildhand is asking questions and writing the Brief | You and buildhand |
| Ready to build | You approved the Brief | buildhand |
| Building | buildhand is making the change | buildhand |
| Checking | buildhand is reviewing and fixing its own work | buildhand |
| Ready to accept | Evidence is ready and waiting for you | You |
| Done | Accepted and merged | Nobody |
| Dropped | Cancelled | Nobody |

The ticket holds everything about a task, so you can stop at any point and pick it up in a
new session with `/buildhand:continue`.

## What you need

- [Claude Code](https://claude.com/claude-code)
- A Jira project, and the Atlassian connector in Claude Code
- A GitHub account and the GitHub command-line tool (`gh`)

You do not need Jira admin rights. buildhand works on a standard board (To Do, In Progress,
Done) and will suggest extra statuses that make the board clearer.

`/buildhand:setup` checks each of these and gives you step-by-step instructions for
anything missing.

## Install

```
claude plugin marketplace add <owner>/buildhand
claude plugin install buildhand@buildhand
```

Then, inside the repository you want to work in:

```
/buildhand:setup
```

## What setup adds to your repository

| File | Purpose |
|---|---|
| `CLAUDE.md` | A short index that every session reads first |
| `docs/buildhand.md` | This repository's settings: Jira project, stage mapping, how to run and test |
| `docs/wordbook.md` | The words your project uses, so they mean one thing everywhere |
| `docs/decisions/` | One dated file per decision, so later work respects it |

## What buildhand will not do

- Merge without your explicit acceptance, or while a check is failing.
- Create anything in your GitHub or Jira account during setup. Those steps stay with you.
- Pick up a ticket that does not carry the buildhand marker.
- Ask you to judge code.

## Status

Version 0.1. Jira is the only supported tracker. Task types, hosted previews and other
trackers are not included yet.

## Licence

MIT. See [LICENSE](LICENSE).
