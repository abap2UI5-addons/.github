"""Synchronise ABAP dependency pins with a published abap2UI5 release."""
import argparse
import base64
import json
from pathlib import Path
import re
import subprocess
import tempfile
import tags as git_tags
import runtime_gate
from rollout import Report

ROOT = Path(__file__).resolve().parent
ORG = "abap2UI5-addons"
CORE = "abap2UI5/abap2UI5"
URL = "https://github.com/" + CORE
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"
CONFIGS = ("abaplint.jsonc", "abaplint-cloud.jsonc", ".github/abaplint/abap_cloud.jsonc",
           ".github/abaplint/abap_702.jsonc")
FILES = CONFIGS + (".github/scripts/unit.mjs", "web/pins.json", ".github/upstream.json")


def run(*args, cwd=None, data=None):
    return subprocess.check_output(args, cwd=cwd, text=True, input=data).strip()


def api(endpoint, **body):
    if body:
        return json.loads(run("gh", "api", endpoint, "--input", "-", data=json.dumps(body)))
    return json.loads(run("gh", "api", endpoint))


def version_tuple(version):
    if not re.fullmatch(VERSION, version):
        raise ValueError(f"Unexpected core version {version}")
    return tuple(map(int, version.split(".")))


def release():
    current = api(f"repos/{CORE}/releases/latest")
    tag = current["tag_name"]
    version_tuple(tag)
    if current["draft"] or current["prerelease"]:
        raise ValueError("Unpublished version")
    # Resolve both before changing any addon. The 702 tag may arrive later.
    return tag, {t: api(f"repos/{CORE}/commits/{t}")["sha"] for t in (tag, tag + "-702")}


def replace_pin(path, text, tag, sha):
    version_tuple(tag)
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Invalid core SHA")
    if path in CONFIGS or path.endswith("unit.mjs"):
        if '"' + URL + '"' not in text:
            if path == "abaplint.jsonc":
                raise ValueError("Missing core dependency")
            return text
        key = r'"branch"' if path in CONFIGS else 'ref'
        pattern = r'("' + re.escape(URL) + r'"\s*,\s*(?://[^\n]*\n\s*)*' + key + r'\s*:\s*")([^"]+)(")'
        target = tag + "-702" if path.endswith("abap_702.jsonc") else tag

        def update(match):
            old = match[2].removesuffix("-702")
            if old not in ("main", "702") and version_tuple(old) > version_tuple(tag):
                raise ValueError(f"Refusing downgrade of {path}")
            return match[1] + target + match[3]

        result, count = re.subn(pattern, update, text)
        if count != 1:
            raise ValueError(f"Expected one core pin in {path}")
        return result
    if path == "web/pins.json":
        old = json.loads(text).get("framework")
        if old is None:
            return text
        key = "framework"
    elif path == ".github/upstream.json":
        dep = json.loads(text)["abap2UI5"]
        if dep["url"] != URL:
            raise ValueError("Unexpected upstream")
        old, key = dep["commit"], "commit"
    else:
        raise ValueError(path)
    if not re.fullmatch("[0-9a-f]{40}", old):
        raise ValueError(path)
    result, count = re.subn(r'("' + key + r'"\s*:\s*")' + old + '"',
                            lambda m: m[1] + sha + '"', text)
    if count != 1:
        raise ValueError(path)
    return result


def sources(folder, name, branch):
    # Never run build scripts or check out symlinks with the writer credential.
    if not re.fullmatch("[a-z0-9-]+", name) or branch not in ("main", "standard"):
        raise ValueError(name)
    run("git", "init", "--bare", "-q", folder)
    run("git", "fetch", "-q", "--depth=1", f"https://github.com/{ORG}/{name}",
        "refs/heads/" + branch, cwd=folder)
    commit = run("git", "rev-parse", "FETCH_HEAD", cwd=folder)
    paths = run("git", "ls-tree", "-r", "--name-only", commit, "--", *FILES, cwd=folder).splitlines()
    if "abaplint.jsonc" not in paths:
        raise ValueError(f"{name} has no ABAP configuration")
    return commit, {p: subprocess.check_output(["git", "show", commit + ":" + p],
                                              cwd=folder, text=True) for p in paths}


def changes(files, tag, sha):
    edits = {}
    for path, text in files.items():
        updated = replace_pin(path, text, tag, sha)
        if text != updated:
            edits[path] = updated
    return edits


def green(pr):
    checks = pr["statusCheckRollup"]
    return (pr["mergeStateStatus"] == "CLEAN"
            and pr["reviewDecision"] in ("", None, "APPROVED")
            and any(c.get("conclusion") == "SUCCESS" for c in checks)
            and all(c.get("status") == "COMPLETED" and
                    c.get("conclusion") in ("SUCCESS", "SKIPPED", "NEUTRAL") for c in checks))


def propose(name, base, parent, edits, tag):
    repo = f"{ORG}/{name}"
    prefix = f"repos/{repo}"
    branch = f"sync/abap2ui5-{tag}-{parent[:12]}"
    title = f"Align with abap2UI5 {tag}"
    # An unrelated update to the base must not leave competing update PRs.
    open_prs = api(f"{prefix}/pulls?state=open&base={base}&per_page=100")
    for item in open_prs:
        source = item["head"]
        if (source["label"].startswith(f"{ORG}:sync/abap2ui5-")
                and source["ref"] != branch):
            raise ValueError(f"{repo}: review existing sync {item['html_url']}")
    # A previous attempt can be resumed. Never overwrite an existing branch.
    existing = api(f"{prefix}/git/matching-refs/heads/{branch}")
    ref = next((r for r in existing if r["ref"] == "refs/heads/" + branch), None)
    if ref:
        head = ref["object"]["sha"]
        pr = api(f"{prefix}/pulls?state=all&head={ORG}:{branch}&base={base}")
        if pr and pr[0]["state"] != "open":
            raise ValueError(f"{repo}: closed sync request needs review")
        # Only the exact single commit we would generate may be merged.
        info = api(f"{prefix}/git/commits/{head}")
        if [p["sha"] for p in info["parents"]] != [parent]:
            raise ValueError(f"{repo}: base changed, review {branch}")
        diff = api(f"{prefix}/compare/{parent}...{head}")
        if {f["filename"] for f in diff["files"]} != set(edits):
            raise ValueError(f"{repo}: unexpected files")
        # Reconstruct the tree including file modes, without executing addon code.
    files = [{"path": p, "mode": "100644", "type": "blob", "content": text}
             for p, text in edits.items()]
    tree = api(f"{prefix}/git/trees", base_tree=api(f"{prefix}/git/commits/{parent}")["tree"]["sha"],
               tree=files)["sha"]
    if ref:
        if tree != info["tree"]["sha"]:
            raise ValueError(f"{repo}: unexpected changes")
    else:
        head = api(f"{prefix}/git/commits", message=title, tree=tree, parents=[parent])["sha"]
        api(f"{prefix}/git/refs", ref="refs/heads/" + branch, sha=head)
        pr = []
    if not pr:
        result = api(f"{prefix}/pulls", head=branch, base=base, title=title,
                     body=f"Synchronise with https://github.com/{CORE}/releases/tag/{tag}.")
        print(result["html_url"])
        return f'[PR opened]({result["html_url"]})'
    number = str(pr[0]["number"])
    state = json.loads(run("gh", "pr", "view", number, "-R", repo, "--json",
                           "headRefOid,baseRefOid,mergeStateStatus,reviewDecision,statusCheckRollup"))
    exact = state["headRefOid"] == head and state["baseRefOid"] == parent
    if exact and green(state):
        run("gh", "pr", "merge", number, "-R", repo, "--squash", "--match-head-commit", head)
        print(repo, "merged", number)
        return f"[PR #{number} merged](https://github.com/{repo}/pull/{number})"
    else:
        if (exact and name == runtime_gate.CONSUMER and
                any(c.get("conclusion") == "FAILURE" for c in state["statusCheckRollup"])):
            retried = runtime_gate.retry(repo, branch, head, tag, api, run)
            if retried:
                print(repo, "retrying failed jobs", retried)
                return f"[Retrying failed jobs](https://github.com/{repo}/actions/runs/{retried})"
        print(repo, "awaiting checks or review", number)
        failed = any(c.get("conclusion") in ("FAILURE", "CANCELLED", "TIMED_OUT")
                     for c in state["statusCheckRollup"])
        reason = "Check failed" if failed else "Waiting for checks or review"
        return f"[{reason} · PR #{number}](https://github.com/{repo}/pull/{number})"


def inventory(rows, commits, tag, downport_core):
    for row in rows:
        if row["repo"] in commits:
            targets = commits[row["repo"]]
            row.update(commit=targets[tag], core=tag, downport=targets.get(tag + "-702"))
    baseline = ROOT / "baseline.json"
    baseline.write_text(json.dumps(rows, indent=2) + "\n")
    variants = ROOT / "variants.json"
    cases = json.loads(variants.read_text())
    for name in cases["702"]:
        cases["702"][name] = downport_core if name == "core" else commits[name][tag + "-702"]
    variants.write_text(json.dumps(cases, indent=2) + "\n")
    run("node", ROOT / "check.mjs", "--write")
    return {"releases/" + p.name: p.read_text() for p in (baseline, variants, ROOT / "MATRIX.md")}


def sync(apply, audit, publish=False):
    report = Report()
    try:
        reconcile(apply, audit, report)
    finally:
        if publish:
            report.publish()


def reconcile(apply, audit, report):
    tag, tags = release()
    report.target = tag
    print("Published core", tag, tags[tag], flush=True)
    rows = json.loads((ROOT / "baseline.json").read_text())
    current = next(r["core"] for r in rows if r["repo"] == "ui-toolkit")
    report.matrix = f"Recorded {current}"
    if version_tuple(current) > version_tuple(tag):
        raise ValueError("Core release moved backwards")
    if apply and current == tag:
        report.matrix += " · no version change, run an audit to verify tags"
        print("The matrix already records this version. Use --audit to verify all tags.")
        return
    report.states = {r["repo"]: "Not checked" for r in rows if r["core"]}
    commits = {}
    pending = []
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        for row in rows:
            name = row["repo"]
            if row["core"] is None:
                continue
            try:
                commit, files = sources(Path(tmp) / name, name, row["branch"])
                edits = changes(files, tag, tags[tag])
                print(name, commit, list(edits) or "aligned", flush=True)
                if edits:
                    pending.append(name)
                    report.states[name] = "Pin update required"
                    if apply:
                        if name == runtime_gate.CONSUMER and not runtime_gate.available(tag):
                            report.states[name] = f"Waiting for {runtime_gate.PACKAGE}@{tag}"
                            print(name, "waiting for", runtime_gate.PACKAGE, tag)
                            continue
                        report.states[name] = propose(name, row["branch"], commit, edits, tag)
                else:
                    repo = f"{ORG}/{name}"
                    downport = ".github/abaplint/abap_702.jsonc" in files
                    targets, missing = git_tags.plan(repo, tag, commit, downport, api)
                    if current == tag:
                        if targets[tag] != row["commit"] or targets.get(tag + "-702") != row.get("downport"):
                            raise ValueError(f"{name}: tag conflicts with the recorded revision")
                    elif targets[tag] != commit:
                        # During a partial rollout a new commit can land after tagging.
                        # Verify the tagged dependency before recording that revision.
                        pinned = api(f"repos/{repo}/contents/abaplint.jsonc?ref={targets[tag]}")
                        text = base64.b64decode(pinned["content"]).decode()
                        if replace_pin("abaplint.jsonc", text, tag, tags[tag]) != text:
                            raise ValueError(f"{name}: existing tag points to another framework")
                    if missing:
                        print(name, "missing tags", list(missing), flush=True)
                        if current == tag:
                            raise ValueError(f"{name}: recorded tag missing, investigate before restoring")
                        if apply:
                            git_tags.create(repo, missing, api)
                        else:
                            pending.append(name)
                    report.states[name] = ("Missing tags" if missing and not apply
                                           else "Tagged · " + ", ".join(targets))
                    commits[name] = targets
            except (ValueError, KeyError, subprocess.CalledProcessError) as error:
                print(name, str(error), flush=True)
                report.states[name] = "Blocked · see workflow log"
                if isinstance(error, ValueError) and "missing successful workflows" in str(error):
                    report.states[name] = "Waiting for successful branch checks"
                if isinstance(error, ValueError) and "702 does not descend" in str(error):
                    report.states[name] = "Waiting for matching 702 downport"
                failures.append(name)
    if failures:
        raise RuntimeError(f"Check these repositories: {failures}")
    if pending:
        print("Pending", pending)
        if audit:
            raise RuntimeError("Core pins differ")
        return
    if current != tag and apply:
        parent = run("git", "rev-parse", "HEAD", cwd=ROOT)
        report.matrix = "Updating inventory · see workflow log"
        report.matrix = propose(".github", "main", parent, inventory(rows, commits, tag, tags[tag + "-702"]), tag)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    sync(args.apply, args.audit, publish=True)
