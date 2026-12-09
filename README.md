# workbench

**dima-lurie's Claude Code plugins, in one marketplace.**

<div align="center">

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/dima-lurie/workbench/badge)](https://scorecard.dev/viewer/?uri=github.com/dima-lurie/workbench) ![macOS](https://img.shields.io/badge/macOS-supported-success?logo=apple) ![Linux](https://img.shields.io/badge/Linux-supported-success?logo=linux)<br>
[![License](https://img.shields.io/github/license/dima-lurie/workbench)](LICENSE) [![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/dimalurie)

</div>

A [Claude Code](https://code.claude.com/docs/en/overview) plugin marketplace. It only lists the plugins: each lives in a repo of its own, with its code, issues and releases, and is installed from that repo's `release` branch.

| Plugin | What it is | Repo |
|---|---|---|
| `blueprint` | A design-record system: what a system should do, and why, kept next to the code | [dima-lurie/blueprint](https://github.com/dima-lurie/blueprint) |
| `caliper` | A repo's own tooling for working with an AI agent: issues, a board, commits, releases and a Python gate | [dima-lurie/caliper](https://github.com/dima-lurie/caliper) |

## Install

In Claude Code:

```
/plugin marketplace add dima-lurie/workbench
/plugin install blueprint@workbench
/plugin install caliper@workbench
```

Both need [uv](https://docs.astral.sh/uv/), on macOS or Linux; Windows is not supported. Each plugin's README says what it does and how to start with it.

## Start a project with both

1. Install both plugins, as above.
2. Set up the repo for caliper: write `.caliper.toml` and run `caliper repo setup`, as [caliper's README](https://github.com/dima-lurie/caliper#start-a-repo) says. The repo then works through issues, a board, reviewed PRs and releases.
3. Keep the design in Blueprint's records, through the `blueprint` command, as [Blueprint's README](https://github.com/dima-lurie/blueprint#readme) says.

## Contributing

This repo only lists the plugins, so it takes no issues. Report a problem or propose something in the plugin's own repo, through its Proposal or Bug report form; see [CONTRIBUTING.md](CONTRIBUTING.md). Report a vulnerability privately, as [SECURITY.md](SECURITY.md) says.

## License

Apache-2.0.
