# Building

Make the change the Brief describes, in a separate working copy, and open a pull request.
The person is not needed in this stage, unless [setup's files](../../../reference/setup-files.md) are not
merged yet.

| | |
|---|---|
| **Reads** | `## Brief` (fetched fresh from the ticket) · `## Change` if present · the project description · `docs/buildhand.md` |
| **Writes** | a working copy and branch · commits · a pull request · `## Change` on the ticket |
| **Ends at** | no gate: on success, carries straight on into Checking |

## 1. Enter

1. **See whether setup's files are merged,** before anything is moved or built, as [Are they
   merged?](../../../reference/setup-files.md#are-they-merged) says. Skip this if the Brief has a section
   `### Outside changes`, if the ticket has a section `## Parts`, or if `## Change` holds a pull request.
   **If any are not merged, the build does not start.** Say why: a build starts from the merged version of the
   project, and these files are not in it. Then [make the offer](../../../reference/setup-files.md#make-the-offer),
   with these two choices:
   - **Merge them and build:** on a yes, follow [Merge them](../../../reference/setup-files.md#merge-them). Once
     they are merged, carry on with 2 without asking again.
   - **Not now:** the task stays at **Ready to build**, or at Building if it was there already. Say that it
     waits for these files, and that continuing it makes the offer again.

   **If you cannot tell, can make no offer, or the merge does not go through,** the build waits in the same way: leave
   the stage as it is, say what is needed, and stop. Each time the build waits, post one `[buildhand]` comment
   that says so, unless the last one already does.
2. Move the task to **Building** (nothing to do if it is already there).
3. **Read the ticket again** with the tracker's Read operation, which checks who wrote it.
   Always, even if this session wrote the Brief: an edit made in the tracker wins over anything
   in the conversation. If there is no `## Brief`, move the task back to Briefing and follow
   [briefing.md](briefing.md). If it has a section `## Parts`, it is a parent, which is never built: follow
   [parents.md](../parents.md#continuing-a-parent) instead.
   **If the Brief has a section `### Outside changes`,** there is nothing to build here: follow
   [outside-changes.md](../outside-changes.md#building-make-the-changes) instead.
4. Tell the person once, in one sentence, that you are building and will come back when
   there is something for them to try.

## 2. Hand the work to a builder

Start one general-purpose helper agent in the foreground. Give it:

- the absolute path of [`../builder-brief.md`](../builder-brief.md), with the instruction
  to read it first and follow it;
- the Brief exactly as just fetched, builder's notes included;
- the task's key, title and link;
- the project description [that counts](../../../reference/project-description.md#which-one-counts), looked up
  now, in full with its Confirmed line, or "none";
- the repository's root as an absolute path, the base branch, and the run and test
  commands from `docs/buildhand.md`;
- the pull request link from `## Change`, once you have checked
  [whose it is](../../../reference/github-authors.md#pull-requests), or "none". Never hand over a
  stranger's pull request, or one from a fork;
- the branch and the working copy named in `## Change`, if it names them: the task has moved, or a
  pull request was refused. Hand them over only if there is no pull request, or the one there passed that
  check;
- the branches and working copies that other open tasks name under `## Change`, or "none", with the
  instruction never to use them;
- how the pull request should refer to the task, if the tracker's file says (for GitHub
  Issues, `Refs #<number>` and never "Closes");
- the instruction: "Do not call the issue tracker. Report back; I update the ticket."

Keep the builder's id. Checking sends it fixes.

Check whose pull request it is for any link the builder reports that you have not checked yet,
before writing it into `## Change`. If the builder reports another branch and working copy than those you
gave it, or you gave it none, write them there too, in place of any named before.

## 3. When the builder reports

The builder ends with exactly one of these.

| Report | Meaning | What you do |
|---|---|---|
| `change-ready <link>` | The pull request is open and its checks are green | Write the link into `## Change`, keeping any branch and working copy named there. Move to **Checking**. Read [checking.md](checking.md) and carry on. |
| `tests-failing` | It could not get the tests to pass in two attempts | Blocker. See below. |
| `checks-stuck <link>` | The automated checks did not finish in time | Ask the person whether to wait again. |
| `base-broken <link>` | The checks fail on something this change did not touch, and the base branch fails too | Blocker: the base branch needs fixing first, as its own task. |
| `brief-unclear <question>` | The Brief does not say what to do in a case that matters | Move back to Briefing with the question under **Still open**. If the cause in the Brief proved wrong, write that there too, with everything the builder found about it. |
| `already-merged <link>` | The pull request was merged outside buildhand | Go to the close-out steps in [acceptance.md](acceptance.md). |

If the builder stops responding or fails outright, start a fresh one once with the same
brief, the names in `## Change` included, plus "an earlier attempt stopped; carry on from what it left on
this task's branch". A second
failure is a blocker.

## Blockers

Tell the person in plain words what happened and what you need from them. Post a
`[buildhand]` comment with the builder's report. Leave the task in **Building**.

Translate before you tell them: not "3 assertions failed in the parser suite", but "the
change breaks how dates are read, and I could not fix it in two attempts. Here is what I
think is going on."
