"""Run offline checks on a source checkout and, optionally, a packaged skill."""

import argparse
import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
DELIVERABLES = {
    "agent-testing": ["Test cases", "Scoring rubrics", "Metrics", "Acceptance criteria"],
    "agent-workflow": ["Workflow flowchart", "Workflow node descriptions"],
    "code-structure": [
        "Annotated project tree",
        "Naming and organization conventions",
        "Module dependency rules",
    ],
    "data-storage": ["Data to save", "Storage locations and lookup"],
    "deployment": ["Delivery and startup", "Release and recovery"],
    "frameworks-and-runtime": ["Frameworks and runtime environments"],
    "frontend": ["Interface behavior"],
    "function-contracts": ["Priorities, inputs and outputs for current tasks"],
    "logging": ["Events to record", "Log destinations and retention"],
    "memory": ["Recall across conversations", "Conversation compression"],
    "operations": ["Operational actions"],
    "project-architecture": ["Component diagram"],
    "role-permissions": ["Role permissions"],
    "runtime-data-dictionary": ["Runtime data dictionary"],
    "settings-dictionary": ["Settings dictionary"],
    "task-scope": ["Use case description", "User roles", "Task definitions and boundaries"],
    "tools-and-services": [
        "Custom function tools",
        "MCP services",
        "CLI tools",
        "A2A agents",
        "Subworkflows",
    ],
}
PLAN_NAMES = set(DELIVERABLES)

OPTIONAL = {
    "data-storage": (
        "A task requires the project to keep data for later use, for example to resume after an "
        "interruption, reopen a saved result or reuse a retrieval result."
    ),
    "deployment": (
        "The project must package or distribute a client, run a service, configure shared "
        "capacity or control a rollout beyond its existing development environment."
    ),
    "frontend": (
        "The project builds or changes a user interface and must decide how controls, screens or "
        "messages interact with the agent."
    ),
    "memory": (
        "The agent recalls information across conversations or automatically compresses "
        "conversation history."
    ),
    "operations": (
        "The project needs ongoing monitoring, alerts, automatic limits, scheduled upkeep or a "
        "recovery procedure for a running agent."
    ),
    "project-architecture": (
        "A current task spans multiple components and developers need a shared view of their "
        "responsibilities or what they exchange."
    ),
    "role-permissions": (
        "The user role list in `task-scope` contains at least two distinct user roles."
    ),
}

REFERENCE_PLANS = {
    "agent-testing": (
        "task-scope function-contracts tools-and-services role-permissions settings-dictionary "
        "runtime-data-dictionary agent-workflow data-storage logging memory frontend"
    ),
    "agent-workflow": (
        "task-scope function-contracts frameworks-and-runtime tools-and-services "
        "role-permissions settings-dictionary runtime-data-dictionary"
    ),
    "code-structure": (
        "task-scope function-contracts frameworks-and-runtime tools-and-services "
        "settings-dictionary runtime-data-dictionary agent-workflow data-storage logging memory "
        "frontend agent-testing deployment operations project-architecture"
    ),
    "data-storage": (
        "function-contracts frameworks-and-runtime tools-and-services settings-dictionary "
        "runtime-data-dictionary agent-workflow"
    ),
    "deployment": (
        "task-scope function-contracts frameworks-and-runtime tools-and-services "
        "role-permissions settings-dictionary runtime-data-dictionary agent-workflow "
        "data-storage logging memory frontend agent-testing"
    ),
    "frameworks-and-runtime": "task-scope function-contracts",
    "frontend": (
        "task-scope function-contracts frameworks-and-runtime role-permissions "
        "settings-dictionary runtime-data-dictionary agent-workflow data-storage memory"
    ),
    "function-contracts": "task-scope",
    "logging": "task-scope tools-and-services runtime-data-dictionary agent-workflow data-storage",
    "memory": (
        "task-scope function-contracts frameworks-and-runtime tools-and-services "
        "role-permissions settings-dictionary runtime-data-dictionary agent-workflow "
        "data-storage logging"
    ),
    "operations": (
        "task-scope function-contracts frameworks-and-runtime tools-and-services "
        "settings-dictionary agent-workflow data-storage logging memory agent-testing deployment"
    ),
    "project-architecture": (
        "task-scope function-contracts frameworks-and-runtime tools-and-services "
        "role-permissions settings-dictionary runtime-data-dictionary agent-workflow "
        "data-storage logging memory frontend deployment operations"
    ),
    "role-permissions": "task-scope function-contracts tools-and-services",
    "runtime-data-dictionary": (
        "task-scope function-contracts frameworks-and-runtime tools-and-services "
        "settings-dictionary"
    ),
    "settings-dictionary": "task-scope function-contracts frameworks-and-runtime tools-and-services",
    "task-scope": "",
    "tools-and-services": "task-scope function-contracts frameworks-and-runtime",
}

TABLE_HEADERS = {
    "agent-testing": [
        "Case name | Task | Input and source | Setup and actions | Expected result",
        "Case name | Criterion | Evaluation method | Scoring rule",
        "Metric name | Scope | Data source | Calculation and unit",
        "Metric name | Minimum test requirements | Pass condition",
    ],
    "agent-workflow": [
        "Node name | Work and executor | Inputs read | Result or update",
    ],
    "data-storage": [
        "Data to save | Later use | When to write | How long to keep it",
        "Saved items | Storage method and location | How to locate the data",
    ],
    "frameworks-and-runtime": [
        "Component or purpose | Confirmed choice",
    ],
    "frontend": [
        "Screen or control | Trigger | Project binding | Visible result",
    ],
    "function-contracts": [
        "Implementation priority | Task name | Input conditions | Output requirements | "
        "Interruption or partial completion",
    ],
    "runtime-data-dictionary": [
        "Field key | Meaning and use | Type and allowed values | Initial value or source",
    ],
    "settings-dictionary": [
        "Setting key | Purpose | Type and allowed values | Default value | "
        "Who can edit it and where | Runtime destination",
    ],
    "task-scope": [
        "Task name | Task function | User role | Task boundary | Scope decision",
    ],
    "tools-and-services": [
        "Tool name | Tasks and purpose | Tool description | Model-supplied parameters | "
        "Runtime inputs | Implementation and effects | Tool result | State updates",
        "Server | Tasks and purpose | Transport | Connection settings | Selected capabilities | "
        "Argument mapping | Results and effects",
        "Command | Tasks and purpose | Arguments and input | Output and effects | Exit status | "
        "Launch settings | Execution environment",
        "Remote agent | Tasks and purpose | Agent Card and endpoint | Request | Completion | "
        "Result | Follow-up",
        "Workflow reference | Tasks and purpose | Input mapping | Parent continuation | "
        "Return mapping",
    ],
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def slug(line: str) -> str:
    label = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line.lower())
    return re.sub(r"[^\w -]", "", label).replace(" ", "-")


def tables(doc: str) -> list:
    return [[[cell.strip() for cell in line.strip("|").split("|")]
             for line in block.strip().splitlines()]
            for block in re.findall(r"(?:^\|.*\|[ \t]*\n)+", doc + "\n", re.M)]


def check_links(path: Path, boundary: Path, excluded: tuple[Path, ...] = ()) -> list[Path]:
    """Resolve local links without fetching remote sites."""
    doc = re.sub(r"```.*?```|`[^`\n]+`", "", read(path), flags=re.S)
    local = []
    for raw in re.findall(r"\]\(([^)\n]+)\)", doc):
        target = urlsplit(raw.strip("<>"))
        if target.scheme or target.netloc:
            continue
        dest = (path.parent / unquote(target.path)).resolve() if target.path else path.resolve()
        assert dest.is_relative_to(boundary), (path, raw)
        if any(dest.is_relative_to(folder) for folder in excluded):
            continue
        assert dest.exists(), (path, raw)
        if target.fragment:
            headings = re.findall(r"^#+ (.+)$", read(dest), re.M)
            assert unquote(target.fragment) in [slug(h) for h in headings], (path, raw)
        local.append(dest)
    return local


def check_readmes(root: Path) -> None:
    for name in ("README.md", "README.zh-CN.md"):
        check_links(root / name, root)
    print("English and Chinese README links OK")


def runtime_files(root: Path) -> set[Path]:
    return {root / "SKILL.md", root / "LICENSE", root / "scripts" / "plan_review.py",
            *(root / "references").rglob("*.md")}


def check_docs(root: Path) -> None:
    refs = root / "references"
    entry = root / "SKILL.md"
    topics = ["requirements", "function-design", "technical-environment", "tools-and-services",
              "data-design", "workflow-design", "supporting-features", "testing", "design-review"]
    nav = read(refs / "planning-discussion-order.md")
    assert re.findall(r"\]\(discussions/([\w-]+)\.md\)", nav) == topics
    discussions = refs / "discussions"
    assert {p.stem for p in discussions.glob("*.md")} == set(topics)
    routes = set()
    owners = set()
    for path in discussions.glob("*.md"):
        doc = read(path)
        assert re.findall(r"^## (.+)$", doc, re.M) == [
            "Objective", "Required Context", "Discussion Procedure", "Plan Updates",
            "Completion Criteria"], path
        assert all(body.strip() for body in re.split("^## .*?$", doc, flags=re.M)[1:])
        routes.update(check_links(path, root))
        owners.update(re.findall(r"\]\(\.\./plans/([\w-]+)\.md", doc))
    assert owners == PLAN_NAMES, PLAN_NAMES - owners
    plans = refs / "plans"
    assert {p.stem for p in plans.glob("*.md")} == PLAN_NAMES
    for name in PLAN_NAMES:
        doc = read(plans / f"{name}.md")
        assert re.findall(r"^## (.+)$", doc, re.M) == [
            "Purpose", "Filename", "Creation Condition", "Update Conditions",
            "Content Requirements", "Format"], name
        assert f"## Filename\n\n`{name}`\n" in doc
        assert "technological documentations/" not in doc and "**Fields**" not in doc
        condition = OPTIONAL.get(name, "Required.")
        assert f"## Creation Condition\n\n{condition}\n" in doc, name
        references = ", ".join(f"`{key}`" for key in REFERENCE_PLANS[name].split()) or "None."
        assert f"**Reference plans** — {references}\n" in doc, name
        assert [" | ".join(t[0]) for t in tables(doc)] == TABLE_HEADERS.get(name, []), name
        headings = [f"{i} — {title}" for i, title in enumerate(DELIVERABLES[name], 1)]
        assert re.findall(r"^### Deliverable (.+)$", doc, re.M) == headings, name
    structure = plans / "code-structure.md"
    layout = re.search(r"```text\n(.+?)\n```", read(structure), re.S)[1]
    assert "draft_review_comments" in layout and "test_comments.py" in layout
    assert structure in check_links(discussions / "design-review.md", root)
    tech = refs / "technical-guidance"
    frameworks = tech / "frameworks"
    assert {p.name for p in frameworks.iterdir()} == {"langchain", "langgraph"}
    guidance = set(tech.rglob("*.md")) - {tech / "index.md"}
    assert len(guidance) == 25
    diagrams = tech / "patterns" / "mermaid-diagrams.md"
    for source in (discussions / "workflow-design.md", discussions / "design-review.md",
                   plans / "agent-workflow.md", plans / "project-architecture.md", plans / "code-structure.md"):
        assert diagrams in check_links(source, root), source
    example = read(diagrams)
    diagram = re.search(r"```mermaid\n(.+?)\n```", example, re.S)[1]
    actions = {row[0].strip("`") for row in tables(example)[-1][2:]}
    assert actions == set(re.findall(r"\b([a-z_]+)(?=[{\[])", diagram))
    assert len(re.findall(r"-\. .+? \.->", diagram)) == 2
    lessons = refs / "development" / "project-lessons.md"
    for source in (entry, discussions / "design-review.md", refs / "development" / "implementation.md"):
        assert lessons in check_links(source, root)
    organization = tech / "patterns" / "code-organization.md"
    assert organization in check_links(discussions / "design-review.md", root)
    assert organization in check_links(refs / "development" / "implementation.md", root)
    assert set(check_links(tech / "index.md", root)) >= guidance
    # Exclude the human index from the reachability test.
    for path in (tech / "patterns").glob("*.md"):
        assert path in routes, path
        routes.update(check_links(path, root))
    assert routes >= guidance, guidance - routes
    pending = [entry]
    visited = set()
    links = 0
    while pending:
        path = pending.pop()
        if path in visited:
            continue
        visited.add(path)
        if path.suffix == ".md":
            doc = read(path)
            assert not any(word in doc for word in ("legacy-skill/", ".planning/", "task-specific requirement/")), path
            assert doc.count("```") % 2 == 0, path
            for rows in tables(doc):
                assert all(len(row) == len(rows[0]) for row in rows), (path, rows[0])
            children = check_links(path, root)
            links += len(children)
            pending.extend(children)
    expected = runtime_files(root) - {root / "LICENSE"}
    assert visited == expected, (expected - visited, visited - expected)
    test = read(plans / "agent-testing.md")
    cases, rubrics, metrics, criteria = tables(test)
    assert all(row[0] == cases[2][0] and row[1] in metrics[2][2] for row in rubrics[2:])
    assert cases[2][0] in metrics[2][1] and metrics[2][0] == criteria[2][0]
    print(f"{len(visited)} linked runtime files, {links} local references, "
          f"{len(topics)} discussions, {len(PLAN_NAMES)} specifications, "
          f"{len(guidance)} technical guides and table contracts OK")


def review(root: Path, project: Path, *args: str) -> str:
    return subprocess.run([sys.executable, "-B", root / "scripts" / "plan_review.py",
                           project, *args], check=True, stdout=subprocess.PIPE, encoding="utf-8").stdout


def snapshot(project: Path) -> dict:
    return {path: (path.read_bytes(), path.stat().st_mtime_ns)
            for path in project.rglob("*") if path.is_file()}


def check_initialization(root: Path) -> tuple[str, str]:
    with TemporaryDirectory() as directory:
        project = Path(directory)
        status = review(root, project, "--template")
        progress = review(root, project, "--progress-template")
        review(root, project)
        assert not any(project.iterdir())
        for args in (("--template",), ("--progress-template",),
                     ("--changed", "agent-workflow"), ("--term", "linked_key")):
            result = subprocess.run(
                [sys.executable, "-B", root / "scripts" / "plan_review.py", project, "--init", *args],
                capture_output=True)
            assert result.returncode == 2, (args, result.stderr)
            assert not any(project.iterdir()), args

    files = {
        "plan/planning-status.md": status,
        "plan/discussion-progress.md": progress,
        "plan/distilled-experiences.md": "# Distilled experiences\n",
        "CHANGELOG.md": "# Changelog\n\n| Changed at | AI agent | Change |\n| --- | --- | --- |\n",
    }
    instructions = read(root / "references" / "development" / "project-instructions.md")
    marker = "<!-- agent-development:project-records -->"
    assert instructions.count(marker) == 1
    # Pair partial records with the two cases for an existing instruction file.
    scenarios = [
        ((), (), "AGENTS.md"),
        (("plan/planning-status.md", "CHANGELOG.md"), ("agent.md",), "agent.md"),
        (("plan/discussion-progress.md", "plan/distilled-experiences.md"),
         ("AGENTS.md", "agent.md"), "AGENTS.md"),
    ]
    for existing, instruction_names, selected in scenarios:
        with TemporaryDirectory() as directory:
            project = Path(directory)
            for name in existing:
                path = project / name
                path.parent.mkdir(exist_ok=True)
                path.write_text(files[name] + "\n保留此记录。\n", encoding="utf-8")
            for name in instruction_names:
                # Preserve the original bytes, including CRLF and an unterminated last line.
                (project / name).write_bytes(f"# {name}\r\n保留项目约定。".encode("utf-8"))
            before = snapshot(project)
            review(root, project, "--init")
            target = project / selected
            expected = {project / name for name in (*files, *instruction_names, selected, "plan")}
            assert set(project.rglob("*")) == expected
            initialized = snapshot(project)
            if instruction_names:
                original = before.pop(target)[0]
                updated = initialized[target][0]
                assert updated.startswith(original)
                appended = updated[len(original):].decode("utf-8").replace("\r\n", "\n")
                assert appended.startswith("\n") and appended.lstrip("\n") == instructions
            else:
                assert read(target) == instructions
            for path, record in before.items():
                assert initialized[path] == record, path
            for name in files.keys() - set(existing):
                assert read(project / name) == files[name], name

            if not instruction_names:
                # A retained marker protects even a fully customized block.
                target.write_text(f"{marker}\n\n请保留自定义规则。\n", encoding="utf-8")
                initialized = snapshot(project)
                review(root, project)
                assert review(root, project, "--template") == status
                assert review(root, project, "--progress-template") == progress
                assert snapshot(project) == initialized
            review(root, project, "--init")
            assert snapshot(project) == initialized
            assert set(project.rglob("*")) == expected
    print("Initialization, instruction selection and preservation, read-only modes and conflicts OK")
    return status, progress


def check_review(root: Path) -> None:
    path = root / "scripts" / "plan_review.py"
    spec = importlib.util.spec_from_file_location("review", path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    guides = helper.read_guides(root / "references")
    assert set(guides) == PLAN_NAMES
    assert {key for key, (trigger, _) in guides.items() if trigger} == OPTIONAL.keys()
    for name, (_, parents) in guides.items():
        assert parents == REFERENCE_PLANS[name].split(), name
        assert len(set(parents)) == len(parents)
        assert set(parents) <= PLAN_NAMES - {name}
    rows, progress = check_initialization(root)
    template = tables(rows)[0]
    assert template[0] == [
        "Planning item", "Developer approval", "Last modified", "Marked unnecessary"]
    body = template[2:]
    assert len(body) == len(PLAN_NAMES) and {row[0] for row in body} == PLAN_NAMES
    assert {"distilled-experiences", "discussion-progress"}.isdisjoint(row[0] for row in body)
    assert all(row[1:] == ["No", "", "No"] for row in body)
    assert re.findall(r"^## (.+)$", progress, re.M) == [
        "Current task", "Current discussion", "Next decision", "Deferred decisions", "Affected plans"]
    impact = helper.affected_plans(guides, "settings-dictionary")
    assert "settings-dictionary" in impact["agent-workflow"]
    assert "agent-workflow" in impact["logging"]
    assert "task-scope" not in impact
    for parent in ("agent-workflow", "tools-and-services", "frameworks-and-runtime",
                   "frontend", "agent-testing", "project-architecture"):
        assert parent in helper.affected_plans(guides, parent)["code-structure"]
    assert "project-architecture" not in helper.affected_plans(guides, "code-structure")
    cycle = {"z": ("", ["x"]), "y": ("", ["z"]), "x": ("", ["y"])}
    assert helper.affected_plans(cycle, "x") == {"z": ["x"], "y": ["z"]}
    assert helper.affected_plans(dict(reversed(cycle.items())), "x") == {"z": ["x"], "y": ["z"]}
    # Check the CLI against isolated metadata only.
    with TemporaryDirectory() as directory:
        folder = Path(directory) / "plan"
        folder.mkdir()
        progress = progress.replace("## Next decision\n\nNone.", "## Next decision\n\n决定归属")
        progress = progress.replace("## Affected plans\n\nNone.", "## Affected plans\n\n- pending row")
        (folder / "discussion-progress.md").write_text(progress, encoding="utf-8")
        rows = rows.replace("| agent-workflow | No | | No |",
                            "| [agent-workflow](agent-workflow.md) | Yes | 2000-01-02T01:02:03+08:00 | No |")
        rows = rows.replace("| frontend | No | | No |", "| frontend | No | | Yes |")
        # A previous overview still has its original approval and resume point.
        old_rows = rows.replace("| code-structure | No | | No |\n", "")
        (folder / "planning-status.md").write_text(old_rows, encoding="utf-8")
        (folder / "agent-workflow.md").write_text("linked_key", encoding="utf-8")
        before = snapshot(folder)
        report = review(root, folder.parent, "--changed", "settings-dictionary", "--term", "linked_key")
        assert "Next decision:\n决定归属" in report and "Affected plans:\n- pending row" in report
        assert "Direct: agent-workflow (approved)" in report and "Direct: frontend (skipped)" in report
        assert "code-structure — no row" in report and "Direct: code-structure (no row)" in report
        assert "Indirect: logging" in report and "agent-workflow.md:1: linked_key" in report
        assert "agent-workflow — file timestamp" in report and "Next numbered" not in report
        assert before == snapshot(folder)
        reason = "宿主提供设置页。自建编辑入口时重新检查。"
        notes = f"\n## Why plans were skipped\n\n- `frontend` — {reason}\n"
        status = folder / "planning-status.md"
        status.write_text(rows + notes, encoding="utf-8")
        explained = review(root, folder.parent, "--changed", "settings-dictionary")
        assert f"frontend — skipped\n  Reason: {reason}" in explained
        assert "Direct: frontend (skipped)" in explained
        assert read(status) == rows + notes
        reopened = rows.replace("| frontend | No | | Yes |", "| frontend | No | | No |")
        status.write_text(reopened + notes, encoding="utf-8")
        reopened_report = review(root, folder.parent)
        assert "frontend — not started" in reopened_report and reason not in reopened_report
        (folder / "planning-status.md").write_text(rows, encoding="utf-8")
        updated = review(root, folder.parent, "--changed", "agent-workflow")
        assert "Direct: code-structure (not started)" in updated
        assert "Source: agent-workflow (approved)" in updated and "Next decision:\n决定归属" in updated
    print("Resume, separate approvals, optional skip reasons, read-only CLI, dependency closure and cycles OK")


def check_acceptance(root: Path) -> None:
    guide = read(root / "references" / "plans" / "agent-testing.md")
    row = tables(guide)[3][2]
    required = re.search(r"\d+", row[1])[0]
    target = re.search(r"\d+%", row[2])[0]
    assert (required, target) == ("10", "90%")

    def judge(n: int, bad_status: set, lost_drafts: set) -> tuple:
        trials = set(range(1, n + 1))
        rate = len(trials - bad_status - lost_drafts) / n
        outcome = "inconclusive" if n < 10 else "met" if rate >= .90 else "missed"
        return rate, outcome

    assert judge(10, {3}, {7}) == (.80, "missed")
    assert judge(10, {3}, {3}) == (.90, "met")
    assert judge(8, set(), set()) == (1, "inconclusive")
    print("Example metric covers different failed runs, a shared failure and insufficient evidence")


def check_bundle(archive: Path) -> None:
    expected = {f"agent-development/{p.relative_to(ROOT).as_posix()}": p
                for p in runtime_files(ROOT)}
    with TemporaryDirectory() as directory:
        with ZipFile(archive) as bundle:
            items = bundle.infolist()
            files = [item.filename for item in items if not item.is_dir()]
            assert len(files) == len(expected) and set(files) == expected.keys(), files
            assert all(name in expected or any(key.startswith(name) for key in expected)
                       for name in bundle.namelist())
            # Check the complete file list and contents before running any extracted code.
            for name, path in expected.items():
                assert bundle.read(name) == path.read_bytes(), name
            bundle.extractall(directory)
        extracted = Path(directory).resolve() / "agent-development"
        check_docs(extracted)
        check_review(extracted)
        check_acceptance(extracted)
    print("Standalone archive matches the source and passes offline checks")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path, help="Optional skill ZIP to verify")
    args = parser.parse_args()
    check_readmes(ROOT)
    check_docs(ROOT)
    check_review(ROOT)
    check_acceptance(ROOT)
    if args.archive:
        check_bundle(args.archive)


if __name__ == "__main__":
    main()
