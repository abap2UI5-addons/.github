"""Build the five v1.0.0 source archives from a local UI Toolkit clone."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

here = Path(__file__).resolve().parent
repo, out = map(Path, sys.argv[1:])
out.mkdir(parents=True, exist_ok=True)
pins = json.loads((here / "variants.json").read_text())
main = next(r["commit"] for r in json.loads((here / "baseline.json").read_text())
            if r["repo"] == "ui-toolkit")
sources = {"main": main, **{branch: pins[branch]["ui-toolkit"] for branch in
           ("702", "standard-#z2ui5#", "702-#z2ui5#", "cloud-#z2ui5#")}}


def git(*args):
    return subprocess.check_output(["git", "-C", repo, *args])


checksums = []
for branch, sha in sources.items():
    suffix = branch.replace("-#z2ui5#", "-namespace")
    dest = out / f"ui-toolkit-1.0.0-{suffix}.zip"
    files = git("ls-tree", "-r", "--name-only", sha, "src").decode().splitlines()
    prefix = "#z2ui5#" if "#" in branch else "z2ui5_"
    for required in ("05/" + prefix + "utk5.tabl.xml", "05/" + prefix + "cl_utk_crud_db.clas.abap",
                     "99/" + prefix + "cl_utk_app_smp_62.clas.abap"):
        if "src/" + required not in files:
            raise ValueError(f"{branch} missing {required}")
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(files + [".abapgit.xml", "LICENSE", "LICENSES-THIRD-PARTY.txt"]):
            revision = main if path.startswith("LICENSE") else sha
            data = git("show", revision + ":" + path)
            if path.endswith(".xml"):
                ET.fromstring(data)
            archive.writestr(zipfile.ZipInfo(path), data, zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(dest) as archive:
        if archive.testzip() is not None:
            raise ValueError(f"Corrupt archive {dest}")
    checksums.append(hashlib.sha256(dest.read_bytes()).hexdigest() + "  " + dest.name)
    print(branch, sha, dest.name, flush=True)
(out / "SHA256SUMS.txt").write_text("\n".join(checksums) + "\n")
