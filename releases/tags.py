"""Plan immutable compatibility tags. GitHub Releases are outside this workflow."""
import re
import subprocess


def refs(repo, tag):
    output = subprocess.check_output(
        ["git", "ls-remote", "https://github.com/" + repo, "refs/heads/702",
         "refs/tags/" + tag, "refs/tags/" + tag + "^{}",
         "refs/tags/" + tag + "-702", "refs/tags/" + tag + "-702^{}"], text=True)
    found = {line.split()[1]: line.split()[0] for line in output.splitlines()}
    return {key: found.get(key + "^{}", sha) for key, sha in found.items()
            if not key.endswith("^{}")}


def check_runs(repo, sha, downport, api):
    runs = api(f"repos/{repo}/actions/runs?head_sha={sha}&per_page=100")["workflow_runs"]
    required = {"embed-mobile": "check-abap", "embed-ui5-control": "deliver"}.get(
        repo.split("/")[-1], "ci")
    needed = {required}
    if downport:
        needed.add("downport" if repo.endswith("/app-interface-monitor") else "ci-702")
    successful = {r["name"] for r in runs if r["head_sha"] == sha and r["conclusion"] == "success"}
    if not needed.issubset(successful):
        raise ValueError(f"{repo}: missing successful workflows {needed - successful} for {sha}")


def plan(repo, tag, main, downport, api):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError("Invalid version")
    remote = refs(repo, tag)
    key = "refs/tags/" + tag
    base = remote.get(key, main)
    targets = {tag: base}
    if downport:
        old = remote.get(key + "-702")
        candidate = old or remote.get("refs/heads/702")
        if not candidate:
            raise ValueError(f"{repo}: no 702 branch")
        if not old:
            parents = api(f"repos/{repo}/git/commits/{candidate}")["parents"]
            if not parents or parents[0]["sha"] != base:
                raise ValueError(f"{repo}: 702 does not descend directly from {base}")
        targets[tag + "-702"] = candidate
    missing = {t: sha for t, sha in targets.items() if "refs/tags/" + t not in remote}
    if missing:
        if base != main:
            raise ValueError(f"{repo}: partial tags refer to an older source")
        check_runs(repo, main, downport, api)
    return targets, missing


def create(repo, missing, api):
    for tag, sha in missing.items():
        ref = "refs/tags/" + tag
        result = api(f"repos/{repo}/git/refs", ref=ref, sha=sha)
        if result["ref"] != ref or result["object"]["sha"] != sha:
            raise ValueError(f"{repo}: unexpected tag response for {ref}")
        print(repo, tag, sha, flush=True)
