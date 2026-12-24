# .github

The community health files of [abap2UI5-addons](https://github.com/abap2UI5-addons),
kept once instead of in every addon. GitHub shows a file of this repository
in every repository of the organisation that has no file of that name of its
own.

| File | |
|---|---|
| [`SECURITY.md`](SECURITY.md) | how to report a security issue - through the Security tab of the repository concerned |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | the Contributor Covenant 2.0 |

What stays in each addon: its `CONTRIBUTING.md` (it names that addon's own
checks and scripts), its `AGENTS.md` and its `README.md`. An addon that needs
a different text keeps a file of its own, and that file wins.

The shared CI of the addons is not here: the reusable workflows live in
[rap-runtime](https://github.com/abap2UI5-addons/rap-runtime/blob/main/.github/ci/README.md).
