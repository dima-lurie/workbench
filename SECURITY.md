# Security policy

## Report a vulnerability

Please report a vulnerability privately, never in an issue or a pull request: on the Security tab of the repo it is in, choose **Report a vulnerability**. Only I can read what you send there. Say what you found, how to reproduce it, and which version or commit you ran.

- In this marketplace: [the form here](https://github.com/dima-lurie/workbench/security/advisories/new).
- In a plugin: its own repo's security policy, [Blueprint's](https://github.com/dima-lurie/blueprint/security/policy) or [caliper's](https://github.com/dima-lurie/caliper/security/policy).

If the button is missing or the form refuses you, email [dimalurie@gmail.com](mailto:dimalurie@gmail.com), without details in the subject.

## What is covered

`.claude-plugin/marketplace.json`: where each plugin is fetched from. A flaw there, such as an entry that points at the wrong repo or branch, reaches everyone who installs from this marketplace. The plugins themselves are covered by their own repos' policies.

## What to expect

This is a one-person project. I read every report, but I cannot promise a time to answer it or to fix what it finds.
