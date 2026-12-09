# dima-lurie's Claude Code plugins

A [Claude Code](https://code.claude.com/docs/en/overview) plugin marketplace. It only lists the plugins; each lives in a repo of its own, with its code, issues and releases, and is installed from its `release` branch.

| Plugin | What it is | Repo |
|---|---|---|
| `blueprint` | A design-record system: what a system should do, and why, kept next to the code | [dima-lurie/blueprint](https://github.com/dima-lurie/blueprint) |
| `caliper` | A repo's own tooling for working with an AI agent: issues, a board, commits, releases and a Python gate | [dima-lurie/caliper](https://github.com/dima-lurie/caliper) |

## Install

In Claude Code:

```
/plugin marketplace add dima-lurie/claude-plugins
/plugin install blueprint@dima-lurie
/plugin install caliper@dima-lurie
```

Both need [uv](https://docs.astral.sh/uv/), on macOS or Linux. Each plugin's README says what it does and how to start with it.

## Issues

Report a problem or propose something in the plugin's own repo. A vulnerability goes to that repo's security policy, privately.

## License

Apache-2.0.
