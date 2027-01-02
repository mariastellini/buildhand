# Acceptance

Show the person that the work does what the Brief said, let them try it, and merge on
their word.

| | |
|---|---|
| **Reads** | `## Brief` · `## Change` · the project description · the pull request's checks |
| **Writes** | `## Acceptance` on the ticket · the merge · the stage |
| **Ends at** | the Acceptance gate, then Done |

**If the Brief has a section `### Outside changes`,** there is nothing to merge: follow
[outside-changes.md](../outside-changes.md#acceptance-show-it-and-close) instead.

## 1. Enter

1. Confirm the stage is **Ready to accept** and `## Change` holds a pull request link.
   Check [whose pull request it is](../../../reference/github-authors.md#pull-requests), if this
   session has not yet. Never try out or merge a stranger's, or one from a fork.
2. Look at the pull request's checks. If any is failing or still running, do not go on:
   a failing check goes back to Checking as a finding, and a running one is waited for.
3. If the pull request is already merged, skip to step 6.
4. If the Brief has a section `### Project description`, compare the description as [Putting a Brief's
   new wording in](../../../reference/project-description.md#putting-a-briefs-new-wording-in) says. A finding goes
   back to Checking.

## 2. Gather evidence first

Before asking the person for anything, run every item under "How we will know it works"
yourself, on the change's branch, in its working copy. Start the project with the run
command from `docs/buildhand.md`.

For each check, capture proof a non-technical person can read: a screenshot of the screen
showing the result, or the relevant few lines of output with a sentence explaining them.

If a check fails when you try it, stop here. Record it as a finding on the pull request's
findings comment, move the task back to **Checking**, and follow
[checking.md](checking.md). Never present a check as passed that you did not see pass.

If a check cannot be run by you (it needs a real account, a device, or someone's
judgement), say so. It is one the person must try themselves.

## 3. Present it

Show the person, in this order:

1. One sentence: what was built.
2. Each check, numbered as in the Brief, with its evidence and a plain verdict.
3. One short paragraph: what Checking found and fixed along the way. If nothing, say so.
4. Any check you could not run, marked clearly as "needs you".

## 4. Offer the guided try

Offer to walk them through trying it themselves: "Would you like to try it? I will start
it and take you through each check." Recommend it for anything people will see or touch.

If they say yes, start the project, give them the address or the command, and take the
checks one at a time: what to do, what they should see, then wait for their answer before
the next.

If something is not right when they try it, it is a finding. Record it, go back to
**Checking**, and return here when it is fixed.

## 5. The Acceptance gate

First say in one sentence whether merging puts this live, or that you do not know, as [Around accepting a
change](../../../reference/releasing.md#around-accepting-a-change) says.

Ask for their decision in these words, so that an acceptance is unmistakable:

- **Accept** - the work does what the Brief said. buildhand merges it.
- **Something is wrong** - they say what; it becomes a finding and goes back to Checking.
- **Not now** - leave it in Ready to accept.

If they accept having tried only some checks, or none, do not argue. Say once which checks
they are accepting on evidence alone, and record it.

Treat only a clear "accept" (or an equally clear yes to this question) in this session as
acceptance. "Looks good", said before you asked, is not.

## 6. Merge and close out

On **Accept**:

1. Check the pull request's checks one more time. Merge only if all are green. Then read
   `docs/buildhand.md` again: if it has a section `## Unfinished switch` or a row Board setup, do
   not merge. Leave the task in Ready to accept, and say that the change to the setup has to be
   finished first, by running `/buildhand:setup` again, and that this task can be continued after.
   Last, unless the pull request is already merged, read the task again: another session may have added
   a link. Full links under `## Blocked by` count too. If it is blocked, do not merge. Leave it in Ready
   to accept, name what it waits for, and stop. Unless it is merged already, repeat
   point 4 of section 1 too, and do not merge if it finds anything.
2. Merge the pull request you checked in section 1 and showed the person, and no other, using
   the merge method recorded in `docs/buildhand.md`.
3. Write `## Acceptance` on the ticket:

   ```markdown
   ## Acceptance

   | Check | Confirmed by |
   |---|---|
   | 1. <check> | Tried by <person> |
   | 2. <check> | Accepted on evidence |

   Accepted on <date>, at commit <short id>. Merged on <date>.
   ```

   If the builder left [another file](../../../reference/project-description.md#writing-the-file) in place of the
   project description, put the Brief's new wording on the ticket, as described there.

4. Move the task to **Done**.
5. Tidy up: update the base branch in the main checkout if it has no uncommitted changes
   (otherwise say it needs updating), and remove the task's working copy and local branch. If
   `## Change` names them, use those names, not the task's key.
6. Find the tasks waiting for this one with Search. Update the blocked mark on each of them,
   as [The blocked mark](../../../reference/rules.md#the-blocked-mark) says. On each waiting
   one, post a `[buildhand]` comment that this one is finished, and either that it is no longer
   blocked or what it still waits for.
7. If the task is a part, look whether its parent can close now, as
   [Closing a parent](../parents.md#closing-a-parent) says.
8. Tell the person in one or two sentences that it is merged and the task is Done. If it is not live yet, end with
   the one line in [Around accepting a change](../../../reference/releasing.md#around-accepting-a-change): how many
   accepted changes are waiting, and how to release them. Ask nothing.

If the merge is refused (a conflict, a rule on the repository, missing permission), do not
force it. Say plainly what stopped it. A conflict goes back to the builder to bring the
branch up to date, then checks run again and you return to step 6 without asking for a
second acceptance, unless what the person tried has changed.
