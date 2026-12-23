# Contributing to HONESTLY

HONESTLY is a publicly available pre-alpha project. Its source repository and first alpha pre-release (`v0.1.0-alpha.1`) were published on 23 December 2026. No stable version has been published. The goal is to improve the quality of AI assistance through clear, testable guidance—not to add more rules or documentation for their own sake.

## Before changing the project

For a substantial change, open an issue first. Describe the user problem and the failure or limitation that motivates the change. Small documentation fixes can go directly into a pull request.

Before proposing another principle, checklist, package, integration, or dependency, explain why the current structure cannot address the problem.

## Working on the repository

1. Create a branch from the current development branch.
2. Keep changes focused. Avoid unrelated formatting or generated-file churn.
3. For Skill changes, edit the canonical source under `.agents/skills/honestly/`; do not maintain a second hand-edited copy for a platform.
4. Keep maintainer research under `docs/research/`. Do not add research notes, test answer keys, or raw evaluation conversations to the distributable Skill.
5. Update documentation when behavior, compatibility, installation, or limitations change.

The Skill is intentionally instruction-only. Do not add executable code, external services, persistent memory, or new dependencies without a specific problem statement, a threat review, and tests that justify the added complexity.

## Validate changes

Run these commands from the repository root:

```bash
python scripts/package_skill.py --check-only
python -m unittest discover -s tests -p 'test_skill_distribution.py' -v
python scripts/package_skill.py
```

The generated `dist/` directory is ignored and should not be committed.

For behavioral changes, add or revise realistic test scenarios. Where practical, compare the same model and host with and without HONESTLY. Record the model/version, host, settings, date, and tools used. A single favorable response is not evidence of improvement.

## Pull requests

A useful pull request explains:

- the problem and why it matters;
- the smallest change that addresses it;
- evidence or a reproducible example;
- tests run and their results;
- security, privacy, licensing, and compatibility effects;
- remaining limitations or trade-offs.

Use synthetic or carefully redacted examples. Do not commit full private conversations, personal data, access tokens, API keys, or user files.

## Licensing

Original project material is licensed under Apache-2.0 within the scope described in `NOTICE`. Third-party research papers and other cited works are not relicensed by this repository. By intentionally submitting an original contribution for inclusion, you agree to offer your contribution under Apache-2.0 unless you clearly identify a different licence before submission. Contributors retain copyright in their own work; no separate CLA is currently required.

## Review standard

Prefer a small, explainable improvement over a broad rewrite. Keep claims proportional to evidence, preserve negative results, and do not describe documentation or packaging tests as proof of behavioral effectiveness.
