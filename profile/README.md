# abap2UI5-addons

Ready-to-use SAP tools, reusable UI components and integrations for [abap2UI5](https://github.com/abap2UI5/abap2UI5).

[Browser demos](#browser-demos) · [Apps](#apps) · [UI development](#ui-development) · [Embedding](#embedding) · [Integration](#integration) · [Installation](#installation)

[Roadmap and pilot tests](https://github.com/abap2UI5-addons/.github/blob/main/ROADMAP.md) · [Compatibility inventory](https://github.com/abap2UI5-addons/.github/blob/main/releases/MATRIX.md) · [Core rollout status](https://github.com/abap2UI5-addons/.github/actions/workflows/core-sync.yml)

## Browser demos

| Try it | What to explore |
| --- | --- |
| [Basis Tools](https://abap2ui5-addons.github.io/app-basis-tools/) | Explore 15 tools, from table maintenance and transports to IDocs and workflow approvals. |
| [SQL Console](https://abap2ui5-addons.github.io/app-sql-console/) | Run a query against sample messages in T100. |
| [Admin Cockpit](https://abap2ui5-addons.github.io/app-admin-cockpit/) | Compare two apps and investigate a delivery error. |
| [Interface Monitor](https://abap2ui5-addons.github.io/app-interface-monitor/) | Correct a customer number and reprocess a failed order. |
| [Custom Controls](https://abap2ui5-addons.github.io/custom-controls/) | Explore charts, a signature pad and other interactive controls. |
| [Report Converter](https://abap2ui5-addons.github.io/abap-cloud-gui/playground) | Convert a classic ABAP report into an abap2UI5 app. Start with a [sample report](https://abap2ui5-addons.github.io/abap-cloud-gui/samples). |

The four app demos use sample data in your browser. No SAP login is required. Reload to reset the data.

## Apps

| Project | What it does | Get started | Browser |
| --- | --- | --- | --- |
| [Basis Tools](https://github.com/abap2UI5-addons/app-basis-tools) | Inspect tables, jobs, locks, transports, IDocs and dumps. | [Tools](https://github.com/abap2UI5-addons/app-basis-tools#tools) | [Demo](https://abap2ui5-addons.github.io/app-basis-tools/) |
| [SQL Console](https://github.com/abap2UI5-addons/app-sql-console) | Run SQL queries, browse results and revisit previous queries. | [Usage](https://github.com/abap2UI5-addons/app-sql-console#usage) | [Demo](https://abap2ui5-addons.github.io/app-sql-console/) |
| [Admin Cockpit](https://github.com/abap2UI5-addons/app-admin-cockpit) | Investigate app usage, slow sessions, errors and security settings. | [Screenshots](https://github.com/abap2UI5-addons/app-admin-cockpit#screenshots) | [Demo](https://abap2ui5-addons.github.io/app-admin-cockpit/) |
| [Interface Monitor](https://github.com/abap2UI5-addons/app-interface-monitor) | Inspect failed messages, correct the payload and retry processing. **In development.** | [Example](https://github.com/abap2UI5-addons/app-interface-monitor#an-example) | [Demo](https://abap2ui5-addons.github.io/app-interface-monitor/) |

**Inside Basis Tools** · [Background Jobs](https://github.com/abap2UI5-addons/app-basis-tools#background-jobs) · [Application Log](https://github.com/abap2UI5-addons/app-basis-tools#application-log) · [IDocs](https://github.com/abap2UI5-addons/app-basis-tools#idocs) · [Short Dumps](https://github.com/abap2UI5-addons/app-basis-tools#short-dumps) · [Approval Inbox](https://github.com/abap2UI5-addons/app-basis-tools#approval-inbox)

## UI development

| Project | What it does | Get started |
| --- | --- | --- |
| [UI Toolkit](https://github.com/abap2UI5-addons/ui-toolkit) | Add popups, value helps, selection options and user layouts. | [Guide](https://github.com/abap2UI5-addons/ui-toolkit#readme) |
| [Custom Controls](https://github.com/abap2UI5-addons/custom-controls) | Add charts, scanners, editors and other controls with ABAP builder classes. | [Live demo](https://abap2ui5-addons.github.io/custom-controls/) |
| [ABAP Cloud GUI](https://github.com/abap2UI5-addons/abap-cloud-gui) | Build report-style apps with selection screens, WRITE lists and ALV. | [Playground](https://abap2ui5-addons.github.io/abap-cloud-gui/playground) |
| [RAP Runtime](https://github.com/abap2UI5-addons/rap-runtime) | Generate list reports and object pages from CDS views and annotations. | [Guide](https://github.com/abap2UI5-addons/rap-runtime#readme) |
| [Frontend Extension](https://github.com/abap2UI5-addons/customer-frontend-extension) | Load your own CSS, icon fonts, libraries and controls. | [Setup](https://github.com/abap2UI5-addons/customer-frontend-extension#installation) |

## Embedding

| Project | What it does | Get started |
| --- | --- | --- |
| [UI5 Control](https://github.com/abap2UI5-addons/embed-ui5-control) | Embed an app in a UI5 view, Fiori elements page or Work Zone card. | [Examples](https://github.com/abap2UI5-addons/embed-ui5-control#the-examples) |
| [Web Component](https://github.com/abap2UI5-addons/embed-webcomponent) | Place an app on a web page using a single custom element. | [Local demo](https://github.com/abap2UI5-addons/embed-webcomponent#run-the-demo) |
| [Excel](https://github.com/abap2UI5-addons/embed-excel) | Read and write workbook data from an ABAP app in Excel. | [Setup](https://github.com/abap2UI5-addons/embed-excel#installation) |
| [Teams](https://github.com/abap2UI5-addons/embed-teams) | Open an app in a Teams tab and send notifications from ABAP. | [Setup](https://github.com/abap2UI5-addons/embed-teams#installation) |
| [Mobile](https://github.com/abap2UI5-addons/embed-mobile) | Try a native iOS or Android shell with scanning, push notifications and biometrics. **Prototype.** | [Sample app](https://github.com/abap2UI5-addons/embed-mobile#installing-the-sample-app) |

## Integration

| Project | What it does | Get started |
| --- | --- | --- |
| [HTTP Connector](https://github.com/abap2UI5-addons/connector-http) | Call an app on another SAP system over HTTP. | [Guide](https://github.com/abap2UI5-addons/connector-http#readme) |
| [RFC Connector](https://github.com/abap2UI5-addons/connector-rfc) | Call an app on another SAP system over RFC. | [Guide](https://github.com/abap2UI5-addons/connector-rfc#readme) |
| [Launchpad KPI](https://github.com/abap2UI5-addons/launchpad-kpi) | Display a live value from an app on a Fiori launchpad tile. | [Guide](https://github.com/abap2UI5-addons/launchpad-kpi#readme) |
| [MCP App Endpoint](https://github.com/abap2UI5-addons/mcp-app-endpoint) | Let an AI agent operate an app with the current user’s authorizations. | [Usage](https://github.com/abap2UI5-addons/mcp-app-endpoint#usage) |
| [Configuration Management](https://github.com/abap2UI5-addons/config-management) | Maintain framework settings in tables and change them at runtime. | [Guide](https://github.com/abap2UI5-addons/config-management#readme) |
| [Lock Manager](https://github.com/abap2UI5-addons/lock-manager) | Keep SAP locks across HTTP requests in a stateless web app. | [Guide](https://github.com/abap2UI5-addons/lock-manager#readme) |

## Installation

Start with [abap2UI5](https://github.com/abap2UI5/abap2UI5). Check the project README for supported releases and dependencies before installing ABAP packages with [abapGit](https://abapgit.org/). For embedded apps, follow the setup instructions for the host application.

[Add-on catalogue](https://abap2ui5-addons.github.io/) · [Catalogue source](https://github.com/abap2UI5-addons/abap2UI5-addons.github.io) · [Framework documentation](https://abap2ui5.github.io/docs/) · [Community guidelines](https://github.com/abap2UI5-addons/.github)
