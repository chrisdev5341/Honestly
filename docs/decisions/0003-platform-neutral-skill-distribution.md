# ADR 0003: Keep one portable skill source and generate host-ready distributions

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decision owners:** HONESTLY maintainers

## Context

HONESTLY is intended to be used in normal ChatGPT conversations, Codex, Claude, and other compatible agent hosts. Storing the source under `.agents/skills/honestly/` enables Codex repository discovery, but that path must not be mistaken for a Codex-only implementation.

The Agent Skills format defines a directory containing `SKILL.md` and optional references, scripts, and assets. HONESTLY also keeps short illustrative before-and-better examples in an examples/ directory; they are part of the portable package but are not normative rules. Maintainer research and evaluation material are stored outside the Skill under `docs/research/`. Hosts differ in how they discover, import, invoke, and execute those packages. ChatGPT also offers a Project-based workflow that can use uploaded project sources and project instructions when native Skills are unavailable.

Maintaining separate hand-edited copies for each platform would create drift and make behavioral evaluations difficult to reproduce.

## Decision

1. Keep one canonical, host-neutral Agent Skill source at `.agents/skills/honestly/`. The directory location additionally serves Codex auto-discovery; the skill contents remain portable.
2. Generate a standard ZIP package with the skill folder at the archive root for hosts that support custom Skill import. Include references, illustrative examples, and the Apache-2.0 license. Exclude maintainer research and evaluation answer keys.
3. Generate one combined Markdown context export containing the main Skill, all runtime references, and illustrative examples for chat surfaces that can use project files and instructions but do not expose native Skill installation. Exclude maintainer research and evaluation answer keys.
4. Document installation and limitations separately for ChatGPT, ChatGPT Projects, Codex, claude.ai, Claude Code, and other Agent Skills-compatible hosts.
5. Do not maintain independently edited copies of the skill for each host. Host-specific extensions require a demonstrated need and a documented adapter or build step.
6. Treat package validation, host loading, and behavioral effectiveness as three separate validation levels.

## Consequences

- One authoritative source reduces instruction drift.
- The ZIP supports upload workflows while keeping the runtime package limited to required instructions, references, examples, and its license. Maintainer dossiers remain in the Git repository only.
- The combined Markdown export is a practical fallback, but it is not equivalent to a native Skill and applies only where it is supplied (for example, within a ChatGPT Project).
- Platform availability, invocation, tools, permissions, and memory differ; portability does not imply identical behavior.
- The packaging utility uses only Python's standard library. It is a distribution helper, not part of HONESTLY's conversational runtime and not required to use the skill.
- Each platform remains marked experimental until a maintainer completes a live smoke test and records the result.

## References

- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI Help: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [OpenAI Help: Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Anthropic Help: How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- [Anthropic: Claude Code skills](https://code.claude.com/docs/en/skills)
- [Agent Skills specification](https://agentskills.io/specification)
