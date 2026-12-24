# Delivery checks

[The installation matrix](MATRIX.md) describes the source revisions. Run
`node releases/check.mjs --remote` to verify them, then `node releases/bundle.mjs`
for the six-project Standard and Cloud check.

## Following abap2UI5

The [sync workflow](../.github/workflows/core-sync.yml) runs twice an hour.
The latest published, stable abap2UI5 release defines the version. Both the
plain tag and its -702 counterpart must resolve before updates begin. The
workflow creates lightweight Git tags matching the framework. It never
publishes GitHub Releases or moves existing tags. Application and tool package versions
are independent of the ABAP dependency.

The scope is every direct ABAP consumer in [baseline.json](baseline.json),
including the examples in embed-ui5-control. A null core excludes the
JavaScript-only embed-webcomponent. Add new consumers to the inventory
with their default branch and the common version.

Each run inspects the default branches. It changes only the framework
dependency, the corresponding unit runner and pinned framework checkouts
where present. It opens one PR per changed repository using the organisation
DEPS_TOKEN, so that ordinary PR checks run. A subsequent run merges only
an exact match for the expected patch on an unchanged base, after checks
and required reviews. Failed or missing checks, or an edited update branch,
require investigation. A closed PR is never reopened automatically.

A green build on the default branch is required before tagging. For projects
with a 702 downport, the corresponding workflow must also pass and the
downport commit must have the default branch commit as its first parent.
The plain X.Y.Z tag points to the checked source, and X.Y.Z-702 points to
that generated downport. A partial push can be resumed. A conflict with
a recorded revision requires investigation. The MCP endpoint checks
framework tags with read-only permissions. Its API version is separate.

After the consumers align, a separate PR records their commits and updates
the matrix. The matrix remains at its last verified version during rollout.
The six-project check reads its framework tag from that matrix. The plain 702 test follows the tagged sources. The namespace
and feature tests below remain separate, reproducible regression fixtures.

Once the matrix has caught up, scheduled runs only check the upstream release.
Run the workflow manually with Apply off for a read-only audit. Locally,
use an authenticated GitHub CLI and run `python3 releases/sync.py --audit`.
Run `python3 -m unittest discover -s releases` for offline tests.

## Reproducing the branch checks

Run `python3 releases/variants.py` from the repository root with Python 3.9+,
Git, Node 22 and npm. The check fetches the commits in [variants.json](variants.json)
without executing code from the downloaded repositories. It checks duplicate
object names and runs abaplint on sources and unit includes together.

The external cross-check on UI Toolkit PRs 81 and 82 reported 24 entries.
Two previous names (app-system-cockpit and sql-console) resolve to app-basis-tools
and app-sql-console. The resulting 14 distinct combinations are covered below.

| Branch | Consumers | Dependencies |
|---|---|---|
| 702 | Basis Tools, SQL Console, ABAP Cloud GUI | Toolkit 702 and the matching downported core |
| standard-#z2ui5#, cloud-#z2ui5#, 702-#z2ui5# | Same three projects for each target | Matching namespace of both toolkit and core |
| feat/job-finder | Basis Tools | Toolkit feat/job-finder with the job step and variant APIs |
| claude/exciting-goodall-7ikyun | Basis Tools | Toolkit main |

Generated namespace branches contain installation files only. Testing them
requires an external config and matching namespace dependencies. The release
check uses the actual generated sources. The two Basis Tools development
branches have separate checks and are outside the release. Historical
abaplint.app results are immutable. These checks cover source compatibility,
not installation or activation on SAP.

When updating the pins, wait for the 702 publication and the subsequent
namespace builds to finish. Inspect the source commit on each generated
branch. An unchanged output tree can retain an earlier source commit.
Keep Job Finder aligned with its own dependency file. Run the checks before
merging new pins.

## Delayed npm publication

Only abap-cloud-gui selects @abap2ui5/node-runtime from the new core pin.
The updater checks that exact public npm version before opening or merging
its update. A 404 defers this consumer until the next poll. Registry errors
fail the run after other consumers have been processed. The recorded
1.153.0 baseline retains its existing 1.152.0 test exception.

After publication, a verified sync PR can retry failed report2UI5 jobs when
the latest attempt logged a missing matching runtime version. The limit is
three total attempts per run. Other failures require investigation. The
DEPS_TOKEN needs Actions write access to rerun failed jobs in abap-cloud-gui.
The read-only audit never retries jobs.

## Rollout status

Open the latest [core sync run](https://github.com/abap2UI5-addons/.github/actions/workflows/core-sync.yml)
and read its summary. During rollout the table covers every direct consumer
and links to its workflows, update PR or retry. The matrix has a separate
status. Green runs can still have pending updates. A scheduled poll with
no version change skips repository checks. Dispatch an audit for a fresh
tag count. The same summary prints locally outside GitHub Actions.
