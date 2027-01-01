# buildhand

buildhand is a Claude Code plugin for anyone who wants to decide what gets built without
running the engineering process themselves. It carries one task at a time from an idea to a merged change, and stops for the owner only
twice: to approve the Brief, and to accept the result.

## How work is done here

Changes to this repository go through buildhand: a task on the tracker, a Brief the owner
approves, a pull request, and the owner's acceptance before anything is merged.

- `/buildhand:cofounder` debates a direction with the owner until they commit to a decision.
- `/buildhand:capture` files an idea or a problem as a task.
- `/buildhand:continue <key>` takes a task forward to the owner's next decision.
- `/buildhand:setup` checks this repository's setup.

Do not commit to the base branch directly for anything beyond a typo; capture a task.

## Read these first

- **Settings:** [`docs/buildhand.md`](docs/buildhand.md) - the tracker, the stage map, and
  how to run and test the project.
- **Words:** [`docs/wordbook.md`](docs/wordbook.md) - what this project's terms mean. Use
  them in code, tasks and prose.
- **Decisions:** [`docs/decisions/`](docs/decisions/) - what has been decided and why.
  Respect them; to change one, record a new decision that replaces it.
