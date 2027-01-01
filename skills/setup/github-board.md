# Setting up a project board

How setup prepares a GitHub Project to show each task's stage and priority. Follow this
only when the person chose the board in this run, or when `docs/buildhand.md` already says
`board`.

A **board** here is a GitHub Project. The tasks themselves are always issues. How cards are
added and moved afterwards is in
[`../../reference/tracker-github.md`](../../reference/tracker-github.md).

**Offer labels instead only while no board is recorded** in `docs/buildhand.md`. Once one is,
the choice is made: setup does not move a repository from a board to labels, or back.

**Nothing is created or changed on GitHub before the person says yes** to a list of exactly
what will be added. Every step before that yes only reads.

Values in `<angle brackets>` below are for you to fill in. Send each change to GitHub once:
if a call fails, read what is there before trying again, so nothing is created twice.

## 1. Check the permission

Changing a board needs the `project` permission on the `gh` sign-in. It is not there by
default, and `read:project` is not enough. Look at the "Token scopes" line of
`gh auth status` for the active account.

- **`project` is listed:** go on.
- **`project` is not listed:** tell the person that GitHub has not yet allowed buildhand to
  change boards, and ask them to run this themselves in a terminal and follow its prompts:

  ```
  gh auth refresh -h github.com -s project
  ```

  Never run it for them. Wait, then check again. Until the permission is there, create
  nothing: no board, no label. If they would rather not allow it, offer labels instead. If
  a board is already recorded, say that buildhand cannot move its cards until this is done,
  and leave it as theirs to do.
- **The sign-in comes from a `GH_TOKEN` or `GITHUB_TOKEN` variable:** `gh auth refresh`
  cannot change it. Ask the person to give that token the `project` permission on GitHub,
  or to sign in with `gh auth login` instead. Then check again.
- **No scopes are shown:** go on. If GitHub later refuses a call for lack of permission,
  come back here.

## 2. Ask where the board comes from

If `docs/buildhand.md` already records a board, skip this question and go to
[step 5](#5-check-a-board-that-is-already-recorded).

Ask whether to create a new board or use one they already have. Recommend a new one unless
their team already follows a board.

- **A new board** belongs to whoever owns the repository. Go to step 3.
- **One they have:** take a link, or show them a list to choose from. A link names the owner
  and the number: `https://github.com/users/<owner>/projects/<number>` or
  `https://github.com/orgs/<owner>/projects/<number>`. To list boards, run this for the
  repository's owner, and again with `@me` if that is someone else:

  ```
  gh project list --owner <login> --limit 1000 --format json
  ```

  Go to step 4.

## 3. Create a new board

First look for a board an earlier, unfinished setup may have left: list the owner's boards
as in step 2. If one already has the title you would use, ask whether to use it (go to
step 4) or to create another.

**Say what will be added, and wait for a yes:**

- a private board named `<repository name> tasks`, linked to the repository. If the
  repository is public, add that only people they invite can see the board until they make
  it public in its settings;
- eight columns, one for each stage: Captured, Briefing, Ready to build, Building,
  Checking, Ready to accept, Done, Dropped;
- a priority on each card: Urgent, Next, Soon, Someday;
- the label `buildhand` in the repository, if it is missing;
- the board's details, in `docs/buildhand.md`.

**On the yes, in this order:**

1. Get the ids of the repository and its owner:

   ```
   gh api graphql -f owner='<repository owner>' -f name='<repository name>' -f query='
   query($owner: String!, $name: String!) {
     repository(owner: $owner, name: $name) { id owner { __typename id login } }
   }'
   ```

2. Create the board, already linked to the repository:

   ```
   gh api graphql -f ownerId='<owner id>' -f repositoryId='<repository id>' -f title='<title>' -f query='
   mutation($ownerId: ID!, $repositoryId: ID!, $title: String!) {
     createProjectV2(input: {ownerId: $ownerId, repositoryId: $repositoryId, title: $title}) {
       projectV2 { id number url }
     }
   }'
   ```

   If GitHub refuses, nothing was created. Tell the person what it said, and offer a board
   they already have, or labels.

3. **Record the board at once** in `docs/buildhand.md`: write the file from
   [`starter/buildhand.md`](starter/buildhand.md) with what is known, or update its GitHub
   Issues block if the file exists. A setup that stops after this point then carries on
   with the same board. Setup fills in the rest of the file later.

4. Turn the built-in `Status` field into the eight columns, as in
   [Changing a field's options](#changing-a-fields-options). A new board has Todo, In
   Progress and Done. Reuse their ids for Captured, Building and Done, and send the other
   five without an id. Keeping the id of Done keeps GitHub's own automation working.

5. Add the priority field:

   ```
   gh project field-create <number> --owner <owner> --name "Priority" --data-type SINGLE_SELECT --single-select-options "Urgent,Next,Soon,Someday"
   ```

   If the name is taken, use `buildhand priority`, and record that name.

6. Add the board view, as in [Adding a board view](#adding-a-board-view). A new project
   opens as a table, so this step is what gives the person columns.

7. Create the label `buildhand` if it is missing:
   `gh label create buildhand --repo <owner/name>`.

8. Read everything back with [the board's details](#reading-the-boards-details): eight
   options on `Status` in stage order, four on the priority field, and a view with layout
   `BOARD_LAYOUT` whose columns are `Status`. Fix what is missing. Never report a step as
   done that you did not see.

9. Finish the record in `docs/buildhand.md`: each stage and each priority maps to the option
   of the same name. Use the board view's address as the board's link.

## 4. Use a board they already have

1. **Read it** with [the board's details](#reading-the-boards-details). If it is not found,
   is closed, or `viewerCanUpdate` is false, say so and go back to step 2: they can choose
   another board, or labels.

2. **Find the field that makes the columns.** It is the single-select field that the board's
   first view with layout `BOARD_LAYOUT` uses for its columns. If there is no such view, or
   its columns are not a single-select field, use `Status`, which every project has.

3. **Match the stages to the columns,** by meaning, not by name. Every stage gets exactly
   one column, and several may share one. With only Todo, In Progress and Done:

   | Stage | Column |
   |---|---|
   | Captured | Todo |
   | Briefing, Ready to build, Building, Checking, Ready to accept | In Progress |
   | Done, Dropped | Done |

   Two limits hold, because GitHub can close an issue when its card reaches a finished
   column. Never match an open stage (the first six) to a column for finished or cancelled
   work, and never match Done or Dropped to a column for work that is still open. If the
   person asks for that, explain why not. If the board has no column for one of the two
   kinds, that column has to be added before the board can be used.

4. **Match the priorities** to a single-select field named `Priority`, or one clearly meant
   for it, highest to lowest. Several priorities may share an option. If there is no such
   field, offer to add one.

5. **Show both matches** and let the person change them.

6. **Offer to add what is missing:** the columns for stages that share one, the priorities
   that share an option or the priority field, and a board view if no view has these columns
   and shows the priority. Say what it gives them: the board shows at a glance which tasks
   are waiting for them. List each thing by name, say that columns and cards already there
   stay as they are, and wait for a yes. They can take all of it, some of it or none.

   - Columns and priorities: [Changing a field's options](#changing-a-fields-options).
   - A missing priority field: the `field-create` call in step 3.
   - A view: [Adding a board view](#adding-a-board-view).

   If `isIssueField` is true for a field, its options belong to the whole organisation. Do
   not offer to change them: use the field as it is, or offer a separate field named
   `buildhand priority`.

   **If they decline,** the board still works. Stages that share a column are told apart by
   the stage written on the ticket, and so are priorities. With no priority field, record
   the field as `none`: the priority is then only on the ticket.

7. **Ask before adding the marker.** If the label `buildhand` is missing from the
   repository, create it on a yes (it can be part of the yes in point 6). buildhand cannot
   work without it, so if they decline, stop here.

8. **Record the board** in `docs/buildhand.md`, on the yes that setup asks for before
   writing files: its owner, number, link, the names of the two fields, and both maps as
   they now stand. The link is the address of the view from point 2 or point 6, or the
   board's own address if it has no board view.

Do not move, edit or remove any card that is already there.

## 5. Check a board that is already recorded

Read [the board's details](#reading-the-boards-details) and compare them with the settings.

- **Everything in the settings is on the board:** it is ready. If stages share a column,
  mention once that columns can be added, and follow step 4 from point 6 if they want that.
- **The maps in the settings are unfinished,** because an earlier setup stopped part-way:
  list what is missing from step 3 and finish it on a yes.
- **A column, a priority or a field in the settings is gone:** name it, and offer to add it
  back or to match that stage again, as in step 4.
- **The board is gone or closed:** say so, and go back to step 2. Tasks are safe: they are
  issues, and each carries its stage and priority.

## Reading the board's details

This only reads. It works the same for a person's board and an organisation's.

```
gh api graphql -f owner='<board owner>' -F number=<board number> -f query='
query($owner: String!, $number: Int!) {
  repositoryOwner(login: $owner) {
    ... on ProjectV2Owner {
      projectV2(number: $number) {
        id number title url closed viewerCanUpdate
        owner { __typename ... on User { login databaseId } ... on Organization { login } }
        fields(first: 100) {
          nodes {
            ... on ProjectV2FieldCommon { id databaseId name dataType }
            ... on ProjectV2SingleSelectField {
              isIssueField
              options { id name color description }
            }
          }
        }
        views(first: 100) {
          nodes {
            id number name layout
            verticalGroupByFields(first: 5) { nodes { ... on ProjectV2FieldCommon { id name } } }
            configuration { visibleFields(first: 100) { nodes { ... on ProjectV2FieldCommon { id name } } } }
          }
        }
      }
    }
  }
}'
```

A view's address is the board's `url` followed by `/views/<view number>`.

## Changing a field's options

**The list you send replaces the whole list.** An option sent without its id is a new one,
and every card in the old one loses its column. So:

1. Read the board's details again, immediately before the change.
2. Build the full list: every option already there, in its present order, each with its
   exact `id`, `name`, `color` and `description`. Then put the new ones in, without an id,
   where they fall in the order of the stages. Leave out nothing and rename nothing. (Only
   on a board setup has just created are the three first options renamed, as step 3 says.)
3. Write the request to a temporary file outside the repository. Each option needs a name,
   a color (`GRAY`, `BLUE`, `GREEN`, `YELLOW`, `ORANGE`, `RED`, `PINK` or `PURPLE`) and a
   description:

   ```json
   {
     "query": "mutation($fieldId: ID!, $options: [ProjectV2SingleSelectFieldOptionInput!]) { updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options}) { projectV2Field { ... on ProjectV2SingleSelectField { id options { id name } } } } }",
     "variables": {
       "fieldId": "<field id>",
       "options": [
         { "id": "<existing id>", "name": "Todo", "color": "GREEN", "description": "<as it was>" },
         { "name": "Briefing", "color": "BLUE", "description": "Questions are being asked and the Brief written" }
       ]
     }
   }
   ```

4. Send it: `gh api graphql --input <file>`.
5. Check the answer: every id that was there before is still there. If one is missing, stop
   and tell the person which column it was.

For a stage's description, use its meaning from
[`../../reference/rules.md`](../../reference/rules.md).

## Adding a board view

The column field and the fields shown on a card are given by their `databaseId`, a plain
number, from the board's details. Use the ids of `Title`, the column field and the priority
field. Write this to a temporary file outside the repository, leaving the priority out if
there is no such field:

```json
{
  "name": "Tasks",
  "layout": "board",
  "vertical_group_by": [<column field databaseId>],
  "visible_fields": [<Title databaseId>, <column field databaseId>, <priority field databaseId>]
}
```

Then send it to the address for the kind of owner the board has:

| `owner.__typename` | Command |
|---|---|
| `Organization` | `gh api --method POST orgs/<login>/projectsV2/<number>/views --input <file>` |
| `User` | `gh api --method POST users/<owner databaseId>/projectsV2/<number>/views --input <file>` |

The answer's `html_url` is the view's address. If GitHub refuses, the board still works as a
table: give the person the steps to do it by hand (open the board, **New view**, **Board**,
then show the priority under **View**, **Fields**, and save), wait, and read the details
again.
