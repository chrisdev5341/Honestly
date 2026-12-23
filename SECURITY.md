# Security policy

HONESTLY is a publicly available pre-alpha project. Its source repository and first alpha pre-release (`v0.1.0-alpha.1`) were published on 23 December 2026. No stable version has been published. The `main` branch is the only maintained branch.

## Scope

Security reports may concern:

- instructions in the Skill that could cause an agent to mishandle tools, permissions, private information, or untrusted content;
- the packaging utility or its generated archive;
- GitHub Actions workflows and release artifacts;
- repository configuration that could expose credentials or private data.

The distributable Skill currently contains Markdown instructions and references; it does not contain executable scripts. The repository's Python packaging utility runs locally or in CI and uses the Python standard library.

## Report privately

Do not publish an unpatched vulnerability, exploit details, credentials, or personal data in a public issue or pull request.

Use GitHub's **Report a vulnerability** option on the repository's Security tab when private vulnerability reporting is enabled. If that option is unavailable, contact the maintainers through the private contact route on the repository owner's GitHub profile and ask for a secure reporting channel before sending technical details.

A useful report includes the affected commit or file, the conditions needed to reproduce the issue, the expected and observed behavior, and the potential impact. Remove real credentials and private user data; synthetic examples are preferred.

The maintainers will acknowledge and assess reports as promptly as practical. Do not assume a report is resolved until a fix or mitigation has been confirmed.

## Security boundaries

HONESTLY is behavioral guidance, not a security boundary. It cannot grant or enforce permissions, validate tool execution at the host boundary, isolate a runtime, or prevent every prompt-injection attack. Those controls belong to the host application and connected tools.

No security certification or guarantee is claimed.
