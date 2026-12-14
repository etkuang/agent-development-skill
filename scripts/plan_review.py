"""Review project plans or explicitly initialize missing project records with --init."""

import argparse
import re
import sys
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path


REFERENCES = Path(__file__).resolve().parents[1] / "references"
PROGRESS_HEADINGS = (
    "Current task",
    "Current discussion",
    "Next decision",
    "Deferred decisions",
    "Affected plans",
)


def read_sections(path: Path) -> dict[str, str]:
    parts = re.split(r"^## (.+)$", path.read_text(encoding="utf-8-sig"), flags=re.M)
    return {title: body.strip() for title, body in zip(parts[1::2], parts[2::2])}


def read_guides(directory: Path) -> dict[str, tuple[str, list[str]]]:
    guides = {}
    for path in sorted((directory / "plans").glob("*.md")):
        sections = read_sections(path)
        name = sections["Filename"].strip("`")
        condition = sections["Creation Condition"]
        updates = sections["Update Conditions"].splitlines()
        references = next(line for line in updates if line.startswith("**Reference plans**"))
        trigger = "" if condition == "Required." else condition
        guides[name] = trigger, re.findall(r"`([^`]+)`", references)
    return guides


def read_overview(path: Path) -> dict[str, tuple[str, str, str]]:
    if not path.is_file():
        return {}
    records = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if len(cells) != 4 or cells[0] == "Planning item" or cells[0].startswith("-"):
            continue
        label, approval, modified, skipped = cells
        link = re.search(r"\((?:\./)?([a-z0-9-]+)\.md\)", label)
        name = link[1] if link else label.lower().replace(" ", "-")
        if name in records:
            raise ValueError(f"Duplicate planning item {name} in {path}")
        records[name] = approval, modified, skipped
    return records


def read_skip_reasons(path: Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    section = read_sections(path).get("Why plans were skipped", "")
    return dict(re.findall(r"^- `([a-z0-9-]+)` — (.+)$", section, re.M))


def review_state(folder: Path, name: str, trigger: str, rows: dict) -> str:
    present = (folder / f"{name}.md").is_file()
    if name not in rows:
        return "untracked file" if present else "no row"
    approval, modified, skipped = rows[name]
    if skipped == "Yes":
        return "skipped" if trigger else "required item marked unnecessary"
    if skipped != "No" or approval not in ("Yes", "No"):
        return "check status values"
    if not present:
        return "approved file missing" if approval == "Yes" else "not started"
    if not modified:
        return "missing modification time"
    return "approved" if approval == "Yes" else "awaiting approval"


def affected_plans(guides: dict, source: str) -> dict[str, list[str]]:
    """Follow reverse references once per plan, including cycles and earlier plans."""
    dependents = defaultdict(list)
    for name, (_, references) in guides.items():
        for parent in references:
            dependents[parent].append(name)
    affected = {}
    pending = deque([source])
    while pending:
        parent = pending.popleft()
        for name in dependents[parent]:
            if name == source:
                continue
            if name not in affected:
                affected[name] = []
                pending.append(name)
            affected[name].append(parent)
    return affected


def status_template(guides: dict) -> str:
    header = ("| Planning item | Developer approval | Last modified | Marked unnecessary |\n"
              "| --- | --- | --- | --- |\n")
    return header + "".join(f"| {name} | No | | No |\n" for name in guides)


def progress_template() -> str:
    return "# Discussion progress\n" + "".join(
        f"\n## {heading}\n\nNone.\n" for heading in PROGRESS_HEADINGS
    )


def add_project_instructions(project: Path) -> None:
    """Keep existing instructions and append the project records section once."""
    candidates = ("AGENTS.md", "agents.md", "agent.md")
    path = next((project / name for name in candidates if (project / name).is_file()),
                project / "AGENTS.md")
    template = (REFERENCES / "development" / "project-instructions.md").read_text(encoding="utf-8")
    marker = template.splitlines()[0]
    existing = path.read_text(encoding="utf-8-sig") if path.is_file() else ""
    if marker in existing.splitlines():
        print(f"Kept {path.name}")
        return
    with path.open("a", encoding="utf-8", newline="\n") as output:
        if existing:
            output.write("\n" if existing.endswith("\n") else "\n\n")
        output.write(template)
    print(f"Added project instructions to {path.name}")


def initialize_project(project: Path, guides: dict) -> None:
    """Keep existing records, fill gaps and add the maintenance instructions."""
    add_project_instructions(project)
    folder = project / "plan"
    folder.mkdir(exist_ok=True)
    records = {
        folder / "planning-status.md": status_template(guides),
        folder / "discussion-progress.md": progress_template(),
        folder / "distilled-experiences.md": "# Distilled experiences\n",
        project / "CHANGELOG.md": (
            "# Changelog\n\n| Changed at | AI agent | Change |\n| --- | --- | --- |\n"
        ),
    }
    for path, content in records.items():
        name = path.relative_to(project).as_posix()
        if path.is_file():
            print(f"Kept {name}")
            continue
        with path.open("x", encoding="utf-8", newline="\n") as output:
            output.write(content)
        print(f"Created {name}")


def report_progress(path: Path) -> None:
    print("Discussion progress")
    if not path.is_file():
        print("No discussion progress recorded.")
        return
    progress = read_sections(path)
    for heading in PROGRESS_HEADINGS:
        print(f"{heading}:")
        print(progress[heading])


def report_stale_revisions(folder: Path, rows: dict, states: dict) -> None:
    """A later filesystem timestamp warrants a content check, not an approval change."""
    print("Possible stale revisions (verify content against the recorded edit time)")
    stale = []
    for name, state in states.items():
        if state not in ("approved", "awaiting approval"):
            continue
        recorded = datetime.fromisoformat(rows[name][1])
        path = folder / f"{name}.md"
        modified = datetime.fromtimestamp(path.stat().st_mtime, tz=recorded.tzinfo)
        if modified.replace(microsecond=0) > recorded:
            stale.append(f"{name} — file timestamp {modified.isoformat(timespec='seconds')}")
    print("\n".join(stale) or "None.")


def report(folder: Path, guides: dict, changed: str | None, term: str | None) -> None:
    overview = folder / "planning-status.md"
    rows = read_overview(overview)
    reasons = read_skip_reasons(overview)
    states = {key: review_state(folder, key, trigger, rows)
              for key, (trigger, _) in guides.items()}
    print(f"Read-only review of {folder}")
    report_progress(folder / "discussion-progress.md")
    print("Approval status from planning-status.md")
    for key in sorted(rows.keys() - guides.keys()):
        print(f"Unrecognized status row: {key}")
    for key, state in states.items():
        print(f"{key} — {state}")
        if state == "skipped" and key in reasons:
            print(f"  Reason: {reasons[key]}")
        trigger = guides[key][0]
        if trigger and state not in ("approved", "skipped"):
            print(f"  Check applicability: {trigger}")
    report_stale_revisions(folder, rows, states)
    if changed:
        print(f"Source: {changed} ({states[changed]})")
        print("Potential impact only. Check each cited decision before proposing edits.")
        for key, parents in affected_plans(guides, changed).items():
            label = "Direct" if changed in parents else "Indirect"
            via = changed if label == "Direct" else ", ".join(parents)
            print(f"{label}: {key} ({states[key]}) via {via}")
            if guides[key][0]:
                print(f"  Recheck applicability: {guides[key][0]}")
    if term:
        print(f"Exact text matches for {term!r}")
        for path in sorted(folder.glob("*.md")):
            for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
                if term in line:
                    print(f"{path.name}:{number}: {line.strip()}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    guides = read_guides(REFERENCES)
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("project", type=Path, help="Target project root")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--init", action="store_true",
                       help="Add project instructions and create missing records in plan/ and CHANGELOG.md")
    modes.add_argument("--template", action="store_true", help="Print an empty status table")
    modes.add_argument("--progress-template", action="store_true",
                       help="Print an empty plan/discussion-progress.md")
    parser.add_argument("--changed", choices=guides, help="Bare name of the changed plan")
    parser.add_argument("--term", help="Case-sensitive identifier or phrase in project plans")
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error(f"Project directory does not exist: {args.project}")
    if (args.init or args.template or args.progress_template) and (
        args.changed is not None or args.term is not None
    ):
        parser.error("Use --init or a template option by itself.")
    if args.init:
        initialize_project(args.project.resolve(), guides)
        return
    if args.template:
        print(status_template(guides), end="")
        return
    if args.progress_template:
        print(progress_template(), end="")
        return
    report(args.project.resolve() / "plan", guides, args.changed, args.term)


if __name__ == "__main__":
    main()
