"""Lint each delivery with its matching core and toolkit, including unit includes."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PINS = json.loads((HERE / "variants.json").read_text())
PROJECTS = ("ui-toolkit", "app-basis-tools", "app-sql-console", "abap-cloud-gui")
TARGETS = {"702": "v702", "702-#z2ui5#": "v702", "standard-#z2ui5#": "v750",
           "cloud-#z2ui5#": "Cloud", "feat/job-finder": "v750",
           "claude/exciting-goodall-7ikyun": "v750"}


def fetch(root, name, repo, commit):
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError(f"Invalid revision for {repo}")
    folder = root / name
    folder.mkdir()
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=folder, text=True).strip()
    git("init", "-q")
    git("fetch", "--quiet", "--depth=1", "https://github.com/" + repo, commit)
    if git("rev-parse", "FETCH_HEAD") != commit:
        raise ValueError(f"Unexpected revision for {repo}")
    git("checkout", "--quiet", "--detach", commit)
    src = folder / "src"
    if not any(src.rglob("*.clas.abap")):
        raise ValueError(f"No sources in {repo}")
    return src


def check(root, target, version):
    pins = PINS[target]
    work = root / target.split("/")[-1]
    work.mkdir()
    fetch(work, "core", "abap2UI5/abap2UI5", pins["core"])
    sources = work / "src"
    sources.mkdir()
    projects = PROJECTS[:2] if "/" in target else PROJECTS
    objects = set()
    for project in projects:
        src = fetch(work, project, "abap2UI5-addons/" + project, pins[project])
        for file in src.rglob("*.xml"):
            key = file.name.lower()
            if key == "package.devc.xml":
                continue
            if key in objects:
                raise ValueError(f"Duplicate object {key} in {project}")
            objects.add(key)
        shutil.move(src, sources / project)
    config = {
        "global": {"files": "/src/**/*.*"},
        "dependencies": [{"folder": "/../api", "files": "/src/**/*.*"},
                         {"folder": "/core", "files": "/src/0[0-2]/**/*.*"}],
        "syntax": {"version": version, "errorNamespace": "^(Z|Y|LCL_|LIF_|/Z2UI5/)"},
        "rules": {rule: True for rule in ("check_syntax", "check_ddic", "parser_error",
                                         "implement_methods", "unknown_types")},
    }
    (work / "abaplint.json").write_text(json.dumps(config))
    print(f"{target}: {len(objects)} objects, {version}", flush=True)
    subprocess.run(["npx", "--yes", "--package=@abaplint/cli@2.120.149",
                    "abaplint", "abaplint.json"], cwd=work, check=True)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        fetch(root, "api", "abapedia/steampunk-2305-api-intersect-702", PINS["api"])
        for branch, language in TARGETS.items():
            check(root, branch, language)
