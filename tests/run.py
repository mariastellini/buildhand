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
check_links()

if problems:
    print(f"\n{len(problems)} problem(s) found")
    sys.exit(1)
print("\nAll checks passed")
