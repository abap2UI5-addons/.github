# Delivery checks

[The installation matrix](MATRIX.md) describes the source revisions. Run
`node releases/check.mjs --remote` to verify them, then `node releases/bundle.mjs`
for the six-project Standard and Cloud check.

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
| 702 | Basis Tools, SQL Console, ABAP Cloud GUI | Toolkit 702 and core 1.153.0-702 |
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

## UI Toolkit v1.0.0

See the [release notes](ui-toolkit-1.0.0.md). To rebuild all five source
archives, use a full UI Toolkit clone containing the commits in the notes.
Run `python3 releases/toolkit.py /path/to/ui-toolkit /path/to/output` from
this checkout at the release preparation commit. In the output directory,
run `sha256sum -c SHA256SUMS.txt`. Compare with the published checksums
when available. The archive builder reads Git objects directly and includes
the license notices in each variant. It does not publish a release.
