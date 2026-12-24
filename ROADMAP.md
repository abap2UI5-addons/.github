# Addon delivery and validation

Use the [source inventory](releases/MATRIX.md) to choose a project and inspect its revision. It records source references and declared targets. Test results belong to a specific combination of commits.

## Milestones

| Milestone | Exit condition |
|---|---|
| Shared foundation | A numbered toolkit release, pinned core, checked installation order, Standard and Cloud bundle builds, separate 702 checks |
| Pilot | A recorded clean install and upgrade on each claimed platform, a failed inbound IDoc recovered in a test client, three anonymised customer reports reconciled, Fiori V2 and V4 tested |
| Adoption | A published toolkit demo, a customer-directory example, a reproducible bundle with release notes, feedback and an upgrade guide |

A prototype demonstrates feasibility. Experimental projects can change their interfaces. Beta requires documented installation and a pilot. Stable requires a release, passing supported-platform checks, reproducible system evidence and an upgrade path. Maintenance accepts compatibility and defect fixes. Unassessed projects have no assigned maturity.

## Installation and upgrades

1. In a development client record the installed commits, package names, exits and transports. Export settings and variants before changing persistent formats. Check for name conflicts.
2. Select a supported ABAP target in the project README. Install the matching framework tag with abapGit in its own package. For the proposed toolkit candidate use 1.153.0 on Cloud and Standard 7.50+, or 1.153.0-702 on older releases. Use the corresponding downported sources consistently.
3. Install external prerequisites and the required addons in [dependency order](releases/MATRIX.md). Keep packages separate. Activate after each import and run ABAP Unit. Check for inactive objects and unresolved references in ADT.
4. For upgrades rehearse the same sequence on a copy. Compare saved layouts and variants before and after the import. Run the tests below under both administrator and restricted accounts. Transport the tested revisions together.
5. On failure stop rollout. Restore the previous application, addon and framework revisions in reverse dependency order under change control. Restore migrated data from the verified backup if required. Repeat smoke tests before reopening access.

## Access review

Classify every operation as display, change, execute, export or configure. Check the real SAP user on the server for every entry point including direct requests and retries. Apply activity and resource checks again before a write. Test denial for missing roles, different user groups and productive clients. Keep the SQL console restricted to developers. Keep native SQL outside the standard business-user profile. Record outcome, user, timestamp and business identifier without sensitive payloads.

## Release evidence

Run `node releases/check.mjs` to validate the manifest, `node releases/check.mjs --remote` with authenticated gh to check GitHub commits, and `node releases/bundle.mjs` for the six-project ABAP source check. Set ADDON_ROOT to a directory of local checkouts for candidate testing. The Cloud check uses the shared 702/Cloud API intersection and omits the Standard-only native SQL package. The combined check excludes unit includes, which the individual project suites run. Check each repository's 702 workflow separately.

For each target record the commits, SAP release, client role, tester, date, expected and actual results and sanitised evidence in the release PR. Keep unknown results open.

| Environment | Acceptance scenario |
|---|---|
| NW 7.02 | Install downports, open a popup and restore a saved layout after an upgrade |
| S/4HANA Standard | Compare the IDoc error with WE02, verify denied retry first, retry a synthetic inbound error once with authorisation and check the resulting document |
| BTP ABAP Environment | Activate Cloud sources, run a permitted Open SQL sample against test data, verify no IDoc adapter is offered |
| Fiori launchpad | Load the embedded app in V2 and V4, check parameter passing, navigation back, reopening, theme changes and session expiry |
| Reports | Convert three approved anonymised reports. Compare selection defaults, row counts, totals, messages and navigation with the originals |
| Browser | Run the toolkit smoke test and create, edit, reload and delete a sample customer. Check that the session resets on a full reload |

Open an issue in the affected repository with the reproduction template. Send security findings privately via [SECURITY.md](SECURITY.md).
