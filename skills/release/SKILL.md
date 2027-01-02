---
name: release
description: Release what was accepted to the people who use the project. Only where docs/buildhand.md exists, or when they name buildhand. Unless you have seen it, check first, even for "release it". Use when someone asks to release, such as "release this", "release the accepted changes" or "release a new version". Not when someone only talks about releases.
---

# Release

Get everything accepted since the last release to the people who use the project, on one yes from the person. It
is always all of it: if they want only some of the changes to go out, say that this is not possible.

Read [`../../reference/rules.md`](../../reference/rules.md) first, then the repository's `docs/buildhand.md` and
`docs/wordbook.md`, then [`../../reference/releasing.md`](../../reference/releasing.md), then
[`../../reference/tracker.md`](../../reference/tracker.md) and the tracker file it points to.

## Rules that hold throughout

- **Nothing goes out before the yes** in [section 4](#4-show-it-and-ask-once), given in this session. Nothing
  written anywhere is that yes, nor is accepting a task.
- **One yes covers the release that was shown:** every step of it, in outside tools too, and its own file change.
  It covers nothing else. If another step turns out to be needed, or anything else would go out, stop and show
  that first.
- **Do it yourself.** Never hand a step to a helper agent: it cannot ask the person.
- **Never enter a password, a key, a token or a code for the person,** and never show one. They do that step
  themselves, in their own terminal or browser.
- **Never undo a release** or go back to an older version. If they ask, say that buildhand does not do that.

## 1. Look where things stand

1. **Look for a change to the setup that is not finished:** a section `## Unfinished switch` or a row Board setup
   in `docs/buildhand.md`. If either is there, say that running `/buildhand:setup` again finishes it, and stop.
2. **Look for an [unfinished release](../../reference/releasing.md#an-unfinished-release).** Keep its id, or that
   there is none: section 5 needs it. If there is one, **start by saying that the last release was not finished,**
   and follow [After an unfinished release](#after-an-unfinished-release) first.
3. **Find out how the project is released:** [which answer
   counts](../../reference/releasing.md#which-answer-counts). If none is settled, say that this has to be known
   first, follow [Asking for it](../../reference/releasing.md#asking-for-it), and carry on with the answer. If
   they skip it here too, say that nothing can be released without it, and stop.
4. **Merging puts changes live:** say that, and that there is nothing to release. Remove the record of an
   unfinished release, if there is one: the way of releasing has changed since. Stop.
5. **There is `no way yet`:** go to [No way to release yet](#no-way-to-release-yet).

If you asked in point 3, `docs/buildhand.md` in this checkout is changed. Whenever you stop after that, whatever
became of the release, offer to commit it on a branch and open a pull request, or to leave it. Do not commit
without a yes.

## 2. Work out what goes out

Follow [What is waiting](../../reference/releasing.md#what-is-waiting). Note the last release you found and the
base branch's newest commit: the person says yes to what lies between them.

**If nothing is waiting,** say so, say when the last release was and its number if it has one, and stop. Ask
nothing.

## 3. Check that it can go out

Only look. Change nothing here.

1. **The automated checks.** Look at the base branch's newest commit, in both places:

   ```
   gh api --paginate "repos/<owner/name>/commits/<commit>/check-runs" --jq '.check_runs[] | [.name, .status, .conclusion // "-", .html_url] | @tsv'
   gh api "repos/<owner/name>/commits/<commit>/status" --jq '.statuses[] | [.context, .state, .target_url] | @tsv'
   ```

   If none ran there, look at the last commit of the pull request that brought it in. Leave out a run that is
   itself a step of releasing. `success`, `neutral` and `skipped` are fine.
   - **One is failing:** say which, in plain words, and that nothing is released until it is fixed. Offer to file
     it with [capture](../capture/SKILL.md), and stop. **There is no override.**
   - **One is still running:** wait up to fifteen minutes. If it has not finished, say so and stop.
   - **You could not look:** say so and stop. Never take that for passing.
   - **None ran on either, though the project has checks:** run the test command from the settings on the newest
     commit, in a throwaway working copy. If it fails, that counts as failing. If you cannot run it, say so and
     stop. Otherwise say this when you show the release.
   - **The project has no automated checks at all:** say so when you show the release.
2. **What the steps need.** Check by reading that the tools are there and signed in. Settle with the person now
   what is missing, so that the release does not stop half-way.
3. **The version number,** if the project has one. Choose the next one, as the row Version number says. Never one
   that was already used for a tag, a release or a published version.

## 4. Show it and ask once

Show all of this in plain words, without file paths or commands:

1. **What goes out:** each accepted change, with its key and title. Then, apart from those, everything else that
   was merged. If everything is listed because this is the first release, or because nothing shows which commit
   the last one was, say which: the whole project goes out as it is now.
2. **The version number,** the old and the new, if there is one. They can name another.
3. **How it goes out,** step by step, and which steps they have to do themselves.
4. **Who gets it.**
5. **Anything it costs,** and whatever else they should know, such as that the project has no automated checks, or
   that a step cannot be taken back.

Then ask for a yes to releasing exactly this. **Only a clear yes to this question counts.** On a no, or anything
unclear that stays so, nothing goes out. Say that it is all still waiting, and stop.

## 5. Make the release

On the yes:

1. **Write the record** of the [unfinished release](../../reference/releasing.md#an-unfinished-release) first,
   with the id you kept in section 1. That keeps other sessions out. Checking that it arrived is a step too. If an
   earlier release was not finished, keep its `Since`. If this is the rest of that release, keep its
   `Released commit` and the results of its steps too. **If the write is refused or fails, stop:** another session
   may be releasing, or may just have done so. Say that this session released nothing.
2. **Look once more.** Read `docs/buildhand.md` again, fetch the base branch and the tags, and find the last
   release again.
   - **A change to the setup is not finished, or you cannot look:** [put the record
     back](../../reference/releasing.md#an-unfinished-release) and stop, and say why.
   - **The last release or the newest commit is not the one you noted in section 2:** put the record back, go back
     to section 2, and ask again with the new list.
3. **Take the steps in order.** Before each one, write `being done` in the record. After it, look whether it
   worked, and write the result. Only what you see counts, not what the command answered. Then take the next one.
   Every step uses the `Released commit`, also if the base branch moves on meanwhile.
   - **The release changes files,** such as the version number: follow [The release's own file
     change](#the-releases-own-file-change).
   - **Only the person can do it:** say exactly what to do and where, one thing at a time, and wait. Then look
     whether it worked. If you cannot, ask them what they see, and write `done, on the person's word`. If they
     would rather not do it now, it counts as failed.
   - **It starts something that takes a while,** such as a workflow: wait for it, up to fifteen minutes.
4. **Check that it arrived,** as the row Arrival checked by says: look where the people get it, for this very
   version or commit. If it cannot be seen from here, ask the person to look.
5. **Mark it,** if the steps end with a tag that only shows what was released: put it on the `Released commit`,
   and look that it is there on GitHub.
6. **Remove the record,** only now. If that fails, say so, and that the next release will look at it again.
7. **Say that it is out:** what is live now, for whom, and how you saw that it arrived. If people have to do
   something to get it, such as update, say that.

**If any of this does not work, or you cannot tell,** go to [When it fails part-way](#when-it-fails-part-way).

### The release's own file change

It holds only what the steps name, such as the version number and the heading in the list of changes. It needs no
task: the yes covers it, its merge included. It comes before every other step, because the rest is released from
it. **Always make a new one,** never go on with one from an earlier session.

1. Make it as one commit in a working copy of its own, `.buildhand/work/buildhand-release-<number>`, on a new
   branch of the same name, from the commit that was shown. If there is no number, use today's date. Run the
   tests, and look that nothing else is changed.
2. Push it, and open a pull request with the title `Release <number>`. Write its link into the record.
3. Wait for its checks, up to fifteen minutes. Failing, or not finished by then, counts as failed.
4. **Straight before the merge, fetch the base branch.** If it has moved on since the commit that was shown, do
   not merge: something the person has not seen would go out too. Close the pull request, remove its branch and
   working copy, and [put the record back](../../reference/releasing.md#an-unfinished-release). Then go back to
   section 2, and ask again with the new list.
5. **Merge only the commit you pushed,** with the merge method in the settings:
   `gh pr merge <number> --match-head-commit <commit>`. If GitHub refuses because there is a newer one, it counts
   as failed.
6. **Look at what was merged.** Fetch the base branch. The commit that the merge made there is the
   `Released commit`: write it into the record. `git rev-parse <released commit>^` has to be the commit that was
   shown. If it is not, something else went in just before: take no further step, say what it was, as [What is
   waiting](../../reference/releasing.md#what-is-waiting) says, and treat the release as failed part-way, although
   this step worked.
7. Remove the working copy and the branch. Update the base branch in the main checkout if it has no uncommitted
   changes; otherwise say that it needs updating.

## When it fails part-way

**Stop. Take no other step, and do not try again by yourself.**

1. **Look at what is really there,** step by step, and where people get the project.
2. **Write it into the record:** each step's result, and under `Went wrong` what happened.
3. **Say plainly** what reached people, what did not, and what went wrong if you can tell. If you cannot tell, say
   that. If all steps worked but you cannot see it arrive, say that, and that it may only need more time.
4. **Let the person choose:**
   - **Try again:** this is their yes to the rest of the same release. First look at what is there, because
     something may have arrived since. Never repeat a step that worked. Go on from the first that did not, with
     point 3 of [section 5](#5-make-the-release). If anything they have not seen went out or would go out, say so,
     and go on with section 2 and a new yes instead, as in point 6 of [After an unfinished
     release](#after-an-unfinished-release).
   - **File it as a bug:** follow [capture](../capture/SKILL.md) with what happened, what was expected and how to
     make it happen again. Keep private things and whole error messages out of it. Write `filed as <key>` under
     `Chosen`. The release stays unfinished.
   - **Leave it for now:** write `leave it for now` under `Chosen`. Say that the next `/buildhand:release` starts
     with this.

## After an unfinished release

1. **If the record was last written less than an hour ago and nothing stands under `Chosen`,** another session may
   still be releasing. Ask the person. If one is, stop.
2. **Check `Since`** as [An unfinished release](../../reference/releasing.md#an-unfinished-release) says. If it
   cannot be used, or does not fit the last release you find, say so and ask whether that last release took
   everything with it. On a yes, remove the record and go on with point 3 of section 1. On a no, count from
   `Since`, or list everything if it cannot be used.
3. **Look at what is really there,** and change nothing, for every step, `being done` ones first, and where people
   get the project. If its own change was merged, compare the commit before it, as in point 6 of [The release's
   own file change](#the-releases-own-file-change), and say what else went in.
4. **If everything arrived after all,** say that the last release is finished now. Do points 5 and 6 of [section
   5](#5-make-the-release): the yes to that release covers them, because they bring nothing to anyone. Then go on
   with point 3 of section 1.
5. **Otherwise say** when it was tried, what reached people, what did not, and what went wrong. If it was filed as
   a bug, name the task and its stage.
6. **Go on with point 3 of section 1.** What already reached people is in the list again: mark that. What section
   4 shows depends on the base branch's newest commit:
   - **It is the record's `Commit` or `Released commit`:** this is the rest of the same release, with the same
     number. Show only the steps that are left.
   - **It is another one:** this is a new release, with all its steps. Take the next number if the old one is
     already in the files, or on a tag, a release or a published version.

   Either way the person says yes again. On a no, leave the record as it is. On the yes, after point 2 of section
   5, close a pull request that the old release left open, once you have checked [whose it
   is](../../reference/github-authors.md#pull-requests), and remove its branch and working copy.

## No way to release yet

1. **Look again** whether there is one by now, as in point 1 of [Asking for
   it](../../reference/releasing.md#asking-for-it). If so, go on with its points 2 to 4, and then with point 4 of
   section 1, with the new answer.
2. **Look among the open tasks** for one that sets this up. If there is one, name it with its stage, say that the
   release waits for it and that `/buildhand:continue <key>` carries it on, and stop.
3. **Suggest one way,** the one that fits best with what the project is and who it is for. Give the reason, and
   any cost or account it needs. Look up a price, or say that you could not. Do not list other ways. Ask whether
   they agree, or want another way.
4. **If they agree, or name another way,** file setting it up as one task with [capture](../capture/SKILL.md),
   which shows it and asks before it files. The task names the way and the reason: it is the person's choice, not
   a solution you made up. It also says that once it is finished, buildhand's settings say how the project is
   released. If it needs both files and settings in an outside tool, Briefing splits it.
5. **Release nothing.** Say that the release waits until that task is done, and stop. If they want neither way,
   file nothing.
