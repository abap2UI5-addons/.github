## UI Toolkit 1.0.0

This first packaged version brings together popups, user-defined table and form layouts, selection variants and range filters. It also includes keyed records in memory and a database-backed customer directory with change tokens for concurrent editing.

### Choose one archive

Install [abap2UI5](https://github.com/abap2UI5/abap2UI5) first, then import the matching toolkit archive with abapGit into a separate package. Use the same namespace for both. The standard Z installation uses core 1.153.0 for ABAP Cloud and Standard 7.50+, or 1.153.0-702 for 7.02–7.40. Each archive contains the full source for one target. Verify it against SHA256SUMS.txt.

| Archive | Target | Toolkit | Core |
|---|---|---|---|
| ui-toolkit-1.0.0-main.zip | Standard 7.50+ and Cloud | [f08e9fa2](https://github.com/abap2UI5-addons/ui-toolkit/tree/f08e9fa2dbc3cfe20dcb6ea5cd3e3234d01c4e41) | [5ad2586a](https://github.com/abap2UI5/abap2UI5/tree/5ad2586a1e076d7875b5b48c7b62279ed4dd9f12) |
| ui-toolkit-1.0.0-702.zip | 7.02–7.40 | [94e8a732](https://github.com/abap2UI5-addons/ui-toolkit/tree/94e8a732acbf45cbaa9e2b79bdc10ccd9d34d9d9) | [d9672148](https://github.com/abap2UI5/abap2UI5/tree/d96721487fa1b5d06773dc88e083977601136b88) |
| ui-toolkit-1.0.0-standard-namespace.zip | Standard 7.50+ /Z2UI5/ | [9e7c4614](https://github.com/abap2UI5-addons/ui-toolkit/tree/9e7c46145e36ca0ceef1ef6cbc6808977f4cab53) | [0ba8a186](https://github.com/abap2UI5/abap2UI5/tree/0ba8a1869b48fdcf1fbd7d21d484eb04d602bfa8) |
| ui-toolkit-1.0.0-702-namespace.zip | 7.02–7.40 /Z2UI5/ | [68f06c2c](https://github.com/abap2UI5-addons/ui-toolkit/tree/68f06c2c0d51ee1a811dc2b1eaa200026360472b) | [c3817c52](https://github.com/abap2UI5/abap2UI5/tree/c3817c52ba2a9b625e9b68734e12a2f370d961e8) |
| ui-toolkit-1.0.0-cloud-namespace.zip | Cloud /Z2UI5/ | [50fd16fb](https://github.com/abap2UI5-addons/ui-toolkit/tree/50fd16fbf361f788a557af39470daffd9b1eeb44) | [7f720ade](https://github.com/abap2UI5/abap2UI5/tree/7f720adebf45707f90ce4b9cb1d643fd2e47c358) |

### Try the example

Start `?app_start=z2ui5_cl_utk_app_smp_62` in the Z installation. Use synthetic data. Create a record, leave the app, reopen it, update and delete the record. A stale change requires reselecting the row. The [browser demo](https://github.com/abap2UI5-addons/ui-toolkit/tree/f08e9fa2dbc3cfe20dcb6ea5cd3e3234d01c4e41/web) resets its temporary database on page reload.

### Upgrade and rollback

- Back up existing layouts and selection variants. Record the installed core and toolkit commits. The legacy layout, popup and range addons can coexist during [migration](https://github.com/abap2UI5-addons/ui-toolkit/blob/f08e9fa2dbc3cfe20dcb6ea5cd3e3234d01c4e41/README.md#switching-from-layout-management-popups-or-range-filter).
- Activate the Dictionary objects before the classes. The sample adds Z2UI5_UTK5 for records scoped by client, user and application. The caller manages commits. Review access controls before using business data.
- Run ABAP Unit and check existing layouts. To roll back, preserve any new records and restore the previous toolkit and matching core revisions under change control. Removing the new table can destroy its contents.

### Verification scope

The toolkit CI covers lint, downport, rename, transpiled unit tests and the browser build. SAP installation, upgrades and customer-system tests remain unverified. This package carries no production certification.
