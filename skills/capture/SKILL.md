---
name: capture
description: File an idea or a problem as a buildhand task with a priority, so it is not lost and can be worked on later. Use when someone says "capture this", "add a task", "log this idea", "note this problem", or describes something they want built or fixed without asking to start on it now.
---

# Capture

Turn what the person said into one task on the tracker, in the stage **Captured**. Capture
is quick: it records the idea faithfully and stops. It does not investigate, design or
build.

Read [`../../reference/rules.md`](../../reference/rules.md) first, then the repository's
`docs/buildhand.md`, then [`../../reference/tracker.md`](../../reference/tracker.md) and
the tracker file it points to.

## Steps

Before anything else, look in `docs/buildhand.md` for a section `## Unfinished switch` or a row
Board setup. If either is there, say that the change to the setup has to be finished first, by
running `/buildhand:setup` again, and stop. File nothing, and ask nothing about the idea.

1. **Understand it in one pass.** From the person's words, work out what they want to be
   able to do, or what is going wrong. If you cannot say that in two sentences, ask one
   question. Ask at most two questions in total; the rest belongs to Briefing.

2. **Check it is not already there.** Search the open tasks for the same idea. If one
   looks like a match, show it and ask whether to add to it or file a new one.

3. **Write the task.**
   - **Title:** what the person will be able to do, or what is wrong, in under ten words.
     Use the wordbook's terms.
   - **Body:** two to five sentences of behaviour, in the person's own words. What happens
     today, what they want instead, and who it matters to. No solution, no file paths.

4. **Set the priority.** Propose one of Urgent, Next, Soon or Someday with a one-line
   reason, and let the person change it. Be honest: the priority decides what is worked on
   next.

5. **Show it and confirm.** Show the title, body and priority. Create the task only after
   the person says yes.

6. **Create.** Use the tracker's Create operation. The description is the body followed by:

   ```markdown
   ## Stage
   Captured, <today's date>
   ```

7. **Report.** Give the task's key and link in one line, and say that
   `/buildhand:continue <key>` starts the Briefing whenever they are ready.

## Several ideas at once

If the person lists several things, capture each as its own task. Show them all together
for one confirmation, then create them in order. If one must be done before another, link
them with the tracker's Link operation.

## Never

- Start Briefing or building from here. Offer `/buildhand:continue` and stop.
- File a task without a priority.
- Rewrite the person's idea into a solution. Record the need.
