# Installation baseline · abap2UI5 1.153.0

Use core 1.153.0 for Standard and Cloud, and 1.153.0-702 for downports. The bundle check examines objects and ABAP syntax for UI Toolkit, Basis Tools, SQL Console, ABAP Cloud GUI, Admin Cockpit and Interface Monitor. Cloud checks exclude native SQL. SAP runtime compatibility remains unverified. Cloud records catalogue declarations. The downport column links to generated 702 sources. A dash means no declaration or no pin found. The source links point to the aligned commits.

| Source | Stage | Git tag | Cloud | Downport tag | Install first |
|---|---|---|---|---|---|
| [abap-cloud-gui](https://github.com/abap2UI5-addons/abap-cloud-gui/tree/3ecdc0e40946bd99f31aae8307b12a85f79a30f9) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/abap-cloud-gui/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/abap-cloud-gui/tree/1.153.0-702) | abap2UI5-addons/ui-toolkit |
| [app-admin-cockpit](https://github.com/abap2UI5-addons/app-admin-cockpit/tree/1b1b89bba0e693a7db02aab646fe2d31e005c2d2) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/app-admin-cockpit/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/app-admin-cockpit/tree/1.153.0-702) | — |
| [app-basis-tools](https://github.com/abap2UI5-addons/app-basis-tools/tree/364b5debf9026b74d3c3bd9cabaab322ffb31360) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/app-basis-tools/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/app-basis-tools/tree/1.153.0-702) | abap2UI5-addons/ui-toolkit |
| [app-interface-monitor](https://github.com/abap2UI5-addons/app-interface-monitor/tree/a556007d0c9c8c313e2f58c1802edcf76992d1a0) | experimental | [1.153.0](https://github.com/abap2UI5-addons/app-interface-monitor/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/app-interface-monitor/tree/1.153.0-702) | — |
| [app-sql-console](https://github.com/abap2UI5-addons/app-sql-console/tree/239e5ae83f69108c645cc096e4650219863c7034) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/app-sql-console/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/app-sql-console/tree/1.153.0-702) | abap2UI5-addons/ui-toolkit |
| [config-management](https://github.com/abap2UI5-addons/config-management/tree/5c50309701ccde3f2619854a8c0310a632a53bc4) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/config-management/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/config-management/tree/1.153.0-702) | — |
| [connector-http](https://github.com/abap2UI5-addons/connector-http/tree/62820f52869d5a59caf8f93d5a164503f2da8577) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/connector-http/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/connector-http/tree/1.153.0-702) | — |
| [connector-rfc](https://github.com/abap2UI5-addons/connector-rfc/tree/fa546b008d62dc5c4cde4b82d41af0172d57d802) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/connector-rfc/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/connector-rfc/tree/1.153.0-702) | — |
| [custom-controls](https://github.com/abap2UI5-addons/custom-controls/tree/cf5be9804eae54aa6488197e65b0c7ef57f1f027) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/custom-controls/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/custom-controls/tree/1.153.0-702) | — |
| [customer-frontend-extension](https://github.com/abap2UI5-addons/customer-frontend-extension/tree/577318e615eca6e2f923059b2ed1056028a954cc) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/customer-frontend-extension/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/customer-frontend-extension/tree/1.153.0-702) | — |
| [embed-excel](https://github.com/abap2UI5-addons/embed-excel/tree/d5eb767c8a350242da93c1a3db846439b656caa0) | prototype | [1.153.0](https://github.com/abap2UI5-addons/embed-excel/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/embed-excel/tree/1.153.0-702) | — |
| [embed-mobile](https://github.com/abap2UI5-addons/embed-mobile/tree/7498ad761e540f8519dbb6d95a51fb3d81e22f98) | prototype | [1.153.0](https://github.com/abap2UI5-addons/embed-mobile/tree/1.153.0) | — | — | — |
| [embed-teams](https://github.com/abap2UI5-addons/embed-teams/tree/511abe9aea2df3af5368473b3604c1284516ff74) | prototype | [1.153.0](https://github.com/abap2UI5-addons/embed-teams/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/embed-teams/tree/1.153.0-702) | — |
| [embed-ui5-control](https://github.com/abap2UI5-addons/embed-ui5-control/tree/0ffe8328ae20d6d33ca734549063b7d63e531786) | experimental | [1.153.0](https://github.com/abap2UI5-addons/embed-ui5-control/tree/1.153.0) | — | — | — |
| [embed-webcomponent](https://github.com/abap2UI5-addons/embed-webcomponent/tree/572430ea2e9c439d612c35d4bff93a5e460e2911) | experimental | — | — | — | — |
| [launchpad-kpi](https://github.com/abap2UI5-addons/launchpad-kpi/tree/3aa118f10a91dc6ef04c07d4a337dbc3cfa8cdbf) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/launchpad-kpi/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/launchpad-kpi/tree/1.153.0-702) | — |
| [lock-manager](https://github.com/abap2UI5-addons/lock-manager/tree/fada59fd9cfb08024688ec548a9fbe12d582e27b) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/lock-manager/tree/1.153.0) | — | [1.153.0-702](https://github.com/abap2UI5-addons/lock-manager/tree/1.153.0-702) | — |
| [mcp-app-endpoint](https://github.com/abap2UI5-addons/mcp-app-endpoint/tree/12846d18dafb2a040492f2d5326c6f4b22176b79) | experimental | [1.153.0](https://github.com/abap2UI5-addons/mcp-app-endpoint/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/mcp-app-endpoint/tree/1.153.0-702) | abap2UI5/headless-frontend |
| [rap-runtime](https://github.com/abap2UI5-addons/rap-runtime/tree/c2d99d32426b9bf5994c92a24ea6736cc32cac15) | experimental | [1.153.0](https://github.com/abap2UI5-addons/rap-runtime/tree/1.153.0) | — | — | — |
| [ui-toolkit](https://github.com/abap2UI5-addons/ui-toolkit/tree/f08e9fa2dbc3cfe20dcb6ea5cd3e3234d01c4e41) | unassessed | [1.153.0](https://github.com/abap2UI5-addons/ui-toolkit/tree/1.153.0) | yes | [1.153.0-702](https://github.com/abap2UI5-addons/ui-toolkit/tree/1.153.0-702) | — |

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
