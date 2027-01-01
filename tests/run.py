"""Checks for the buildhand plugin. Run from anywhere: python3 tests/run.py

The plugin is made of instructions, so these checks read the text. They confirm that the
files fit together, not that an instruction works when it is followed.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = [
    "Captured", "Briefing", "Ready to build", "Building",
    "Checking", "Ready to accept", "Done", "Dropped",
]
PRIORITIES = ["Urgent", "Next", "Soon", "Someday"]
OPEN_STAGES = STAGES[:6]

problems = []


def check(ok, message):
    print(("ok   " if ok else "FAIL ") + message)
    if not ok:
        problems.append(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def section(text, heading):
    """The text under a heading, up to the next heading of the same or a higher level."""
    lines = text.splitlines()
    if heading not in lines:
        return ""
    level = len(heading) - len(heading.lstrip("#"))
    start = lines.index(heading) + 1
    for end in range(start, len(lines)):
        found = re.match(r"(#+) ", lines[end])
        if found and len(found.group(1)) <= level:
            return "\n".join(lines[start:end])
    return "\n".join(lines[start:])


def table(text, first_column, second_column):
    """The rows of the table with these two column names, or an empty list."""
    rows, inside = [], False
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells == [first_column, second_column]:
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not set(line) <= set("|-: "):
            rows.append(cells)
    return rows


def check_map(rows, names, where):
    check([row[0] for row in rows] == names, f"{where} lists each of: {', '.join(names)}")
    check(bool(rows) and all(len(row) == 2 and row[1] for row in rows),
          f"{where} gives a value for every row")


def check_manifests():
    for path in sorted((ROOT / ".claude-plugin").glob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
            check(True, f"{path.name} is valid JSON")
        except ValueError as error:
            check(False, f"{path.name} is valid JSON: {error}")


def check_settings_starter():
    starter = read("skills/setup/starter/buildhand.md")
    github = section(starter, "### GitHub Issues")
    jira = section(starter, "### Jira")
    labels = section(github, "#### Shown with labels")
    board = section(github, "#### Shown on a board")

    settings = dict(table(github, "Setting", "Value"))
    display = settings.get("Stages and priorities shown with", "")
    check("`labels`" in display and "`board`" in display,
          "the starter's display setting offers labels and board")
    check(bool(labels.strip()), "the starter describes the labels display")
    check(bool(board.strip()), "the starter describes the board display")

    board_settings = dict(table(board, "Setting", "Value"))
    for name in ("Board owner", "Board number", "Board link", "Stage field", "Priority field"):
        check(name in board_settings, f"the starter's board display has the setting {name}")

    board_stages = table(board, "Stage", "Column")
    check_map(board_stages, STAGES, "the board's stage map")
    check(len({row[1] for row in board_stages}) == len(STAGES),
          "a new board has a separate column for each stage")
    check_map(table(board, "buildhand", "Board priority"), PRIORITIES, "the board's priority map")
    check_map(table(jira, "Stage", "Status"), STAGES, "the Jira stage map")
    check_map(table(jira, "buildhand", "Jira priority"), PRIORITIES, "the Jira priority map")


def check_github_reference():
    reference = read("reference/tracker-github.md")
    display = section(reference, "## The display: labels or a board")
    labels = section(display, "### With labels")
    check("no such setting" in display, "a repository with no display setting uses labels")
    check_map(table(labels, "Stage", "Stage label"), STAGES, "the GitHub stage labels")
    for stage in OPEN_STAGES:
        check(f"`stage: {stage.lower()}`" in labels, f"there is a label for {stage}")
    for priority in PRIORITIES:
        check(f"`priority: {priority.lower()}`" in labels, f"there is a label for {priority}")

    operations = section(reference, "## The operations")
    for operation in ("Edit description", "Comment", "Link"):
        check(f"**{operation}.**" in operations, f"{operation} is described for GitHub")
    for name in ("### With labels", "### With a board"):
        for operation in ("Create", "Read", "Move", "Search"):
            check(f"**{operation}.**" in section(operations, name),
                  f"{operation} is described for GitHub, {name[4:].lower()}")


def code_blocks(text, language):
    """The fenced code blocks of one language, without the indent they have inside a list."""
    found = re.findall(rf"^( *)```{language}\n(.*?)^\1```", text, re.M | re.S)
    return [re.sub(rf"^{indent}", "", block, flags=re.M) for indent, block in found]


def json_block(text):
    """The first JSON example in the text, with unquoted <placeholders> turned into text."""
    blocks = code_blocks(text, "json")
    if not blocks:
        return {}
    filled = re.sub(r'(?<=[\[ ])<([^<>]+)>(?=[,\]])', r'"\1"', blocks[0])
    try:
        return json.loads(filled)
    except ValueError:
        return {}


def check_close_reasons():
    operations = section(read("reference/tracker-github.md"), "## The operations")
    for name in ("### With labels", "### With a board"):
        text = section(operations, name)
        for stage, reason in (("Done", "completed"), ("Dropped", '"not planned"')):
            lines = [line for line in text.splitlines()
                     if re.match(rf" *- (To )?{stage}:", line) and "gh issue close" in line]
            check(len(lines) == 1 and f"--reason {reason}`" in lines[0],
                  f"{name[4:].lower()}, a task moved to {stage} is closed as {reason}")


def check_display_question():
    setup = read("skills/setup/SKILL.md")
    step = setup.partition("**5a.")[2].partition("**5b.")[0]
    rows = re.findall(r"^ *\| ([^|]+?) \|", step, re.M)
    check(rows == ["Display", "Labels", "A project board"],
          "setup asks about labels and a project board")
    check("(github-board.md)" in step, "setup follows the board instructions")


def check_board_setup():
    setup = read("skills/setup/github-board.md")
    new_board = section(setup, "## 3. Agree a new board")
    for intro, names in (("- eight columns, one for each stage: ", STAGES),
                         ("- a priority on each card: ", PRIORITIES)):
        lines = [line for line in new_board.splitlines() if line.startswith(intro)]
        check(len(lines) == 1 and lines[0][len(intro):].rstrip(";").split(", ") == names,
              f"a new board is agreed with: {', '.join(names)}")
    check("- a board view named" in new_board, "a new board's view is part of what is agreed")

    changes = section(setup, "## 6. Make the changes")
    options = re.findall(r'--single-select-options "([^"]*)"', changes)
    check(options == [",".join(PRIORITIES)], "the priority field is created with every priority")
    check("| Board setup | unfinished, new board |" in changes,
          "an unfinished board setup is recorded")

    request = json_block(section(setup, "## Changing a field's options"))
    query = request.get("query", "")
    check("$options: [ProjectV2SingleSelectFieldOptionInput!]" in query
          and "updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options})" in query,
          "the request that changes a field's options sends them")
    sent = request.get("variables", {}).get("options", [])
    check(bool(sent) and "id" in sent[0]
          and all({"name", "color", "description"} <= set(option) for option in sent),
          "options are sent with their details, and existing ones with their id")

    view = json_block(section(setup, "## Adding a board view"))
    check(view.get("layout") == "board", "the view that is added is a board")
    check(view.get("vertical_group_by") == ["column field databaseId"],
          "the view's columns are the column field")
    check({"Title databaseId", "priority field databaseId"} <= set(view.get("visible_fields", [])),
          "the view's cards show the title and the priority")


def check_changing_choices():
    """Every recorded choice can be changed, and a switch is described in a safe order."""
    text = read("skills/setup/change-choices.md")
    setup = read("skills/setup/SKILL.md")
    checklist = section(setup, "## 1. Check everything, then show the checklist")
    check("(change-choices.md)" in checklist, "setup goes through the choices after the checklist")

    choices = section(text, "## 2. Go through every choice")
    header = "| Choice | Applies to | Setting in `docs/buildhand.md` | If it changes |"
    check(header in choices, "the choices that can be changed are listed in a table")
    rows = [[cell.strip() for cell in line.strip("|").split("|")]
            for line in choices.partition(header)[2].splitlines() if line.startswith("| ")]
    covered = {(row[1], name.strip()) for row in rows for name in row[2].split(",")}

    # Everything the starter records is a choice, unless it is listed here with a reason.
    not_choices = {
        "Tracker", "Repository", "GitHub repository",     # where tasks and code are kept
        "Site", "Site id (`cloudId`)", "Project key",     # where tasks are kept
        "Automated checks",                               # found by setup, not chosen
    }
    starter = read("skills/setup/starter/buildhand.md")
    github = section(starter, "### GitHub Issues")
    board = section(github, "#### Shown on a board")
    parts = {
        "GitHub Issues": github.partition("#### ")[0],
        "a board": board,
        "Jira": section(starter, "### Jira"),
        "every project": section(starter, "## Repository"),
    }
    for where, part in parts.items():
        names = [row[0] for row in table(part, "Setting", "Value")]
        names += re.findall(r"^\*\*(Stage map|Priority map)\.\*\*", part, re.M)
        for name in names:
            # On GitHub the marker is always the same label.
            if name in not_choices or (where, name) == ("GitHub Issues", "Task marker"):
                continue
            check((where, name) in covered, f"the setting {name} ({where}) can be changed")

    agreed = section(text, "## 3. Say what will change, and get one yes")
    check("**wait for a yes**" in agreed, "changes wait for a yes")
    check("**If every answer was kept,**" in agreed, "keeping every answer changes nothing")

    switch = section(text, "## 4. Make the switch")
    steps = re.findall(r"^### (Step [A-Z]\. .+)$", switch, re.M)
    check(steps == [
        "Step A. Record the switch",
        "Step B. Write the stage and the priority on every open task",
        "Step C. Show every open task the new way",
        "Step D. Check every open task",
        "Step E. Remove the old way",
        "Step F. Clear the record",
    ], "a switch records, writes, shows, checks, removes and clears, in that order")
    record, write, show, _, remove, clear = [
        section(switch, f"### {step}") for step in steps] if len(steps) == 6 else [""] * 6
    check("   ## Unfinished switch\n" in record and "| Next step | B |" in record,
          "an unfinished switch is recorded with its next step")
    for direction in ("From labels", "From a board", "In Jira"):
        check(f"**{direction}" in write, f"the priority is written on the task: {direction.lower()}")
    for direction in ("To a board", "To labels", "In Jira"):
        check(f"- **{direction}" in show, f"open tasks are shown the new way: {direction.lower()}")
    for direction in ("From labels", "To labels", "Cards on the old board", "In Jira"):
        check(f"- **{direction}" in remove, f"the old way is removed: {direction.lower()}")
    check("--remove-label" not in write + show, "no old label comes off before the check")
    check("remove the whole `## Unfinished switch` section" in clear, "the record is cleared last")
    check(bool(section(text, "## 5. Finish a switch that stopped")), "a stopped switch can be finished")

    cards = section(text, "## Taking cards off a board")
    check('labels: ["buildhand"]' in cards and "gh project item-delete" in cards,
          "only the cards of buildhand's issues are taken off a board")


def check_unfinished_switch_stops_work():
    places = {
        "rules": section(read("reference/rules.md"), "## This repository's settings"),
        "Create and Move": section(read("reference/tracker.md"), "## The seven operations"),
        "capture": section(read("skills/capture/SKILL.md"), "## Steps").partition("1. **")[0],
        "continue": section(read("skills/continue/SKILL.md"), "## Start").partition("1. **")[0],
    }
    for name, text in places.items():
        check("`## Unfinished switch`" in text and "Board setup" in text
              and "stop" in text and "`/buildhand:setup`" in text,
              f"an unfinished switch stops work: {name}")


def check_no_choice_is_final():
    banned = ("never offer labels", "does not move a repository from one to the other",
              "the choice is made", "keeps the display already chosen", "without asking about it")
    found = [f"{path}: {phrase}" for path in ("skills/setup/SKILL.md", "skills/setup/github-board.md",
                                               "reference/tracker-github.md", "README.md")
             for phrase in banned if phrase in " ".join(read(path).split())]
    check(not found, "nothing says a choice cannot be changed" + "".join(f"\n       {f}" for f in found))


def check_links():
    """Every relative link in a Markdown file leads to a file, and to a heading if it names one."""
    def anchors(path):
        headings = re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M)
        return {re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-") for heading in headings}

    broken = []
    files = [path for path in ROOT.rglob("*.md")
             if not {".buildhand", ".git", "node_modules"} & set(path.relative_to(ROOT).parts)]
    for path in files:
        # A starter's links are relative to the place it is written to, not to where it is kept.
        if "starter" in path.parts:
            continue
        for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target):
                continue
            file_part, _, anchor = target.partition("#")
            destination = (path.parent / file_part).resolve() if file_part else path
            if not destination.exists() or (anchor and anchor not in anchors(destination)):
                broken.append(f"{path.relative_to(ROOT)} -> {target}")
    check(not broken, "every link between files works" + "".join(f"\n       {b}" for b in broken))


check_manifests()
check_settings_starter()
check_github_reference()
check_close_reasons()
check_display_question()
check_board_setup()
check_changing_choices()
check_unfinished_switch_stops_work()
check_no_choice_is_final()
check_links()

if problems:
    print(f"\n{len(problems)} problem(s) found")
    sys.exit(1)
print("\nAll checks passed")
