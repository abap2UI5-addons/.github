"""Release-specific npm dependency of the report2UI5 runtime and browser jobs."""
import json
import re
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

CONSUMER = "abap-cloud-gui"
PACKAGE = "@abap2ui5/node-runtime"


def available(tag):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError("Invalid runtime version")
    try:
        with urlopen(f"https://registry.npmjs.org/@abap2ui5%2fnode-runtime/{tag}", timeout=15) as response:
            metadata = json.load(response)
    except HTTPError as error:
        if error.code == 404:
            return False
        raise ValueError(f"npm registry HTTP {error.code}") from error
    except (URLError, OSError) as error:
        raise ValueError("npm registry unavailable") from error
    if (metadata.get("name") != PACKAGE or metadata.get("version") != tag
            or not metadata.get("dist", {}).get("tarball")):
        raise ValueError("Unexpected npm registry response")
    return True


def retry(repo, branch, head, tag, api, run):
    # Only called after checking the exact PR tree, base, head and npm version.
    runs = api(f"repos/{repo}/actions/runs?head_sha={head}&event=pull_request&per_page=100")
    for job in runs["workflow_runs"]:
        if (job["path"] != ".github/workflows/report2ui5.yaml"
                or job["event"] != "pull_request" or job["head_branch"] != branch
                or job["head_sha"] != head or (job.get("head_repository") or {}).get("full_name") != repo
                or job["conclusion"] != "failure" or job["status"] != "completed"
                or not 1 <= job["run_attempt"] < 3):
            continue
        number = str(int(job["id"]))
        log = run("gh", "run", "view", number, "-R", repo, "--attempt",
                  str(job["run_attempt"]), "--log-failed")
        package = re.escape(f"{PACKAGE}@{tag}") + r"(?![\w+-])"
        if any(re.search(package, line) and re.search(
                r"No matching version found|No match found for version|not in this registry|E404|ETARGET", line)
               for line in log.splitlines()):
            run("gh", "run", "rerun", number, "-R", repo, "--failed")
            return number
    return None
