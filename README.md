<p align="center"><img src="assets/banner.svg" alt="workbench: a workbench drawn as a blueprint, with a caliper and two squares on it" width="280"></p>

# workbench

**Two Claude Code plugins for building with an AI agent: one runs the work, one keeps the design.**

<div align="center">

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/dima-lurie/workbench/badge)](https://scorecard.dev/viewer/?uri=github.com/dima-lurie/workbench) ![macOS](https://img.shields.io/badge/macOS-supported-success?logo=apple) ![Linux](https://img.shields.io/badge/Linux-supported-success?logo=linux)<br>
[![License](https://img.shields.io/github/license/dima-lurie/workbench)](LICENSE) [![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/dimalurie)

</div>

## Try it

1. **Add the marketplace.** Paste into [Claude Code](https://code.claude.com/docs/en/overview):

   ```
   /plugin marketplace add dima-lurie/workbench
   ```

2. **Install the plugins.** One, or both:

   ```
   /plugin install caliper@workbench
   /plugin install blueprint@workbench
   ```

3. **Set up your repo.** Open it in Claude Code and run:

   ```
   /caliper:init
   /blueprint:init
   ```

   Each walks you through its steps, one at a time.

You now have:

- **With caliper:** a board, issue forms, git hooks, CI checks, a protected `main` and a release workflow. Your agent works issue by issue, through reviewed PRs.
- **With Blueprint:** a tree of design records in `blueprint/`. Each decision, with its why, sits next to the code. *(Work in progress: the record commands work, the lifecycle skills do not exist yet.)*

Needs macOS or Linux, and [uv](https://docs.astral.sh/uv/).

## The plugins

| Plugin | What it gives you | Start with | Repo |
|---|---|---|---|
| `caliper` | A repo's tooling for work with an AI agent: issues, a board, commits, releases and a Python gate. | `/caliper:init` | [dima-lurie/caliper](https://github.com/dima-lurie/caliper) |
| `blueprint` | A design-record system: what a system should do, and why, kept next to the code. | `/blueprint:init` | [dima-lurie/blueprint](https://github.com/dima-lurie/blueprint) |

## How it works

- **It only lists.** Each plugin lives in a repo of its own, with its code, issues and releases.
- **Releases only.** A plugin installs from its repo's `release` branch, never from `main`.
- **Checked.** CI holds each entry against the plugin's own manifest on that branch.

## More

- Each plugin's README says what it does and how to start: [caliper](https://github.com/dima-lurie/caliper#readme), [Blueprint](https://github.com/dima-lurie/blueprint#readme).
- This repo takes no issues. Report a problem or propose something in the plugin's own repo: [CONTRIBUTING.md](CONTRIBUTING.md).
- Report a vulnerability privately: [SECURITY.md](SECURITY.md).

## License

Apache-2.0.
