# buildhand

buildhand is a Claude Code plugin for anyone who wants to decide what gets built without
running the engineering process themselves. It carries one task at a time from an idea to a merged change, and stops for the owner only
twice: to approve the Brief, and to accept the result. Changes in an outside tool are live at once, so it also
asks before each of those.

## How work is done here

Changes to this repository go through buildhand: a task on the tracker, a Brief the owner
approves, a pull request, and the owner's acceptance before anything is merged.
A task that only changes settings in an outside tool has no pull request: the owner says yes to each
change instead, and then accepts the result. A release needs no task, only the owner's yes.

- `/buildhand:cofounder` debates a direction with the owner until they commit to a decision.
- `/buildhand:capture` files a bug or an idea as a task.
- `/buildhand:continue <key>` takes a task forward to the owner's next decision.
- `/buildhand:release` releases what was accepted to the people who use the project, on the owner's yes.
- `/buildhand:setup` checks this repository's setup.

Do not commit to the base branch directly for anything beyond a typo; capture a task.

## Read these first

- **Settings:** [`docs/buildhand.md`](docs/buildhand.md) - the tracker, the stage map, and
  how to run, test and release the project.
- **Words:** [`docs/wordbook.md`](docs/wordbook.md) - what this project's terms mean. Use
  them in code, tasks and prose.
- **Decisions:** [`docs/decisions/`](docs/decisions/) - what has been decided and why.
  Respect them; to change one, record a new decision that replaces it.
