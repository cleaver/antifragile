"""Check this collection's intentionally narrow Markdown conventions."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
REQUIRED = {"antifragile"} | {
    "antifragile-" + suffix
    for suffix in "architecture patterns verification correct review formal tdd".split()
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check():
    for name in ("README.md", "DESIGN.md", "evaluations/README.md"):
        require((ROOT / name).is_file(), f"Missing {name}")
    names = {path.name for path in SKILLS.iterdir() if path.is_dir()}
    require(names == REQUIRED, f"Unexpected or missing skills {names ^ REQUIRED}")
    for name in sorted(names):
        path = SKILLS / name / "SKILL.md"
        require(path.is_file(), f"Missing {path}")
        match = re.fullmatch(
            r"---\nname: ([a-z0-9-]{1,64})\ndescription: ([A-Za-z][^\n:#]{0,1023})\n"
            r"---\n\n# [^\n]+\n\n(.+)", path.read_text(encoding="utf8"), re.S
        )
        require(match and match[1] == name and match[3].strip(), f"Invalid skill {name}")

    entry = SKILLS / "antifragile" / "SKILL.md"
    routes = set()
    for path in ROOT.rglob("*.md"):
        body = path.read_text(encoding="utf8")
        links = re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", body)
        require(len(links) == body.count("]("), f"Malformed link in {path}")
        for link in links:
            target = (path.parent / link).resolve()
            scope = SKILLS if SKILLS in path.parents else ROOT
            require(not Path(link).is_absolute() and scope in target.parents
                    and target.is_file(), f"Broken or external link {link} in {path}")
            if path == entry:
                routes.add(target)
    for name in names - {"antifragile"}:
        require(SKILLS / name / "SKILL.md" in routes, f"Missing route {name}")
    print(f"Structural checks passed for {len(names)} skills")


if __name__ == "__main__":
    check()
