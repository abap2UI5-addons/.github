# Installation baseline · 23 December 2026

Public source snapshots before the roadmap changes. This is an inventory. No combined SAP validation is claimed. Cloud and 702 record catalogue declarations. A dash means no declaration or no pin found. The release column is independent of the snapshot.

| Source | Stage | Core lint ref | Cloud | 702 | Latest release | Install first |
|---|---|---|---|---|---|---|
| [abap-cloud-gui](https://github.com/abap2UI5-addons/abap-cloud-gui/tree/d34ce437bff8433c62c09b82a826a3c0aaf0da91) | unassessed | 1.152.0 | yes | yes | v1.0.0 | abap2UI5-addons/ui-toolkit |
| [app-admin-cockpit](https://github.com/abap2UI5-addons/app-admin-cockpit/tree/e16c1ee30d747bf06a0fad12dce077d87b9fb51f) | unassessed | main | yes | yes | — | — |
| [app-basis-tools](https://github.com/abap2UI5-addons/app-basis-tools/tree/bdc1bbeac6abf1037a74a28dfcded15faaa593e7) | unassessed | main | yes | yes | — | abap2UI5-addons/ui-toolkit |
| [app-interface-monitor](https://github.com/abap2UI5-addons/app-interface-monitor/tree/bd6eb44fe883fbee6fc96ece22b184d3bb7ec364) | experimental | main | yes | yes | — | — |
| [app-sql-console](https://github.com/abap2UI5-addons/app-sql-console/tree/56ebd449cfa9edeb1a6112bbe72606c2b54d9f6c) | unassessed | 1.152.0 | yes | yes | 1.134.0 | abap2UI5-addons/ui-toolkit |
| [config-management](https://github.com/abap2UI5-addons/config-management/tree/55895f10b553697315c1aab7ff9f77583a4b1d80) | unassessed | main | — | yes | — | — |
| [connector-http](https://github.com/abap2UI5-addons/connector-http/tree/d2214572e3e5eccce8e869d887cedf5d0c0d088c) | unassessed | main | — | yes | — | — |
| [connector-rfc](https://github.com/abap2UI5-addons/connector-rfc/tree/f6d0b65891a1aabf2d81f957fc4f1138a2c3d684) | unassessed | main | — | yes | 1.139.0 | — |
| [custom-controls](https://github.com/abap2UI5-addons/custom-controls/tree/6d4915dd1d15ca9411ae0ba860b1c5729f6bc92f) | unassessed | main | yes | yes | 1.151.0-702 | — |
| [customer-frontend-extension](https://github.com/abap2UI5-addons/customer-frontend-extension/tree/ec77692f43b621b2157cad5ba0f4f23d5faaf59c) | unassessed | main | — | yes | 1.151.0-702 | — |
| [embed-excel](https://github.com/abap2UI5-addons/embed-excel/tree/cee343196a8d2adaeb77b2c1e42243679b4f3bca) | prototype | main | — | yes | — | — |
| [embed-mobile](https://github.com/abap2UI5-addons/embed-mobile/tree/75592e5740de2ac887414d6fb28f3393b981e630) | prototype | main | — | — | — | — |
| [embed-teams](https://github.com/abap2UI5-addons/embed-teams/tree/03c04906725505b989b8cf26885277397164a28b) | prototype | main | — | yes | — | — |
| [embed-ui5-control](https://github.com/abap2UI5-addons/embed-ui5-control/tree/94d722130a3c114ac280055f053ce44361810385) | experimental | — | — | — | v0.3.0 | — |
| [embed-webcomponent](https://github.com/abap2UI5-addons/embed-webcomponent/tree/572430ea2e9c439d612c35d4bff93a5e460e2911) | experimental | — | — | — | — | — |
| [launchpad-kpi](https://github.com/abap2UI5-addons/launchpad-kpi/tree/a3fcc8ad22630051936fd70d00e3736cba62962a) | unassessed | main | — | yes | 1.139.0 | — |
| [lock-manager](https://github.com/abap2UI5-addons/lock-manager/tree/78dfd64bccabc4113c307d143855d43c150a145b) | unassessed | main | — | yes | — | — |
| [mcp-app-endpoint](https://github.com/abap2UI5-addons/mcp-app-endpoint/tree/786c4c1843a6852d22d5183b3e4f0d6e61d4d4ea) | experimental | main | yes | — | — | abap2UI5/headless-frontend |
| [rap-runtime](https://github.com/abap2UI5-addons/rap-runtime/tree/c1755e433673d11a8537a44b433b9803ea0767e7) | experimental | main | — | — | — | — |
| [ui-toolkit](https://github.com/abap2UI5-addons/ui-toolkit/tree/c5ce28796af47fb71d4bfbec6ece95b40ee49ef9) | unassessed | main | yes | yes | — | — |

## Dependency order

Start with abap2UI5. Select only the required projects. Install external dependencies in the order shown above. The sequence below covers dependencies within this organisation.

1. ui-toolkit
2. abap-cloud-gui
3. app-admin-cockpit
4. app-basis-tools
5. app-interface-monitor
6. app-sql-console
7. config-management
8. connector-http
9. connector-rfc
10. custom-controls
11. customer-frontend-extension
12. embed-excel
13. embed-mobile
14. embed-teams
15. embed-ui5-control
16. embed-webcomponent
17. launchpad-kpi
18. lock-manager
19. mcp-app-endpoint
20. rap-runtime
