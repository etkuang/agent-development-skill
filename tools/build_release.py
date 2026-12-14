"""Build the installable skill from its public runtime files."""

import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    entry = ROOT / "SKILL.md"
    header = entry.read_text(encoding="utf-8").split("---", 2)[1]
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', header, re.M)[1]
    output = ROOT / "dist" / f"agent-development-v{version}.zip"
    files = [entry, ROOT / "LICENSE", ROOT / "scripts" / "plan_review.py",
             *sorted((ROOT / "references").rglob("*.md"), key=Path.as_posix)]
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w") as archive:
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            item = ZipInfo(f"agent-development/{relative}")
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, path.read_bytes(), compress_type=ZIP_DEFLATED)
    print(f"{output} ({len(files)} files)")


if __name__ == "__main__":
    main()
