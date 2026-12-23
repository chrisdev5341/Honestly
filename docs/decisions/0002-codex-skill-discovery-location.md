# ADR 0002: Place the canonical skill in Codex's repository discovery path

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decision owners:** HONESTLY maintainers

## Context

The initial portable skill package was stored under `skills/honestly/`. That is a reasonable generic package location, but it is not the documented repository-local discovery location used by Codex. HONESTLY's first practical host evaluation is planned in Codex, so the skill must be discoverable without a manual per-machine installation step.

Current Codex documentation states that repository skills are discovered from `.agents/skills/` in the current working directory and parent directories up to the repository root. It also documents explicit invocation through `$skill-name` and inspection through `/skills`.

## Decision

Use `.agents/skills/honestly/` as the single canonical source of the HONESTLY skill and its references.

Do not maintain a second copy under `skills/honestly/`; duplicate instruction sources can drift and make test results ambiguous.

Add explicit Codex installation and invocation instructions. Keep the skill folder itself in the portable Agent Skills format so it can be copied into other compatible hosts using their documented installation conventions.

## Consequences

- Codex can discover HONESTLY when the repository is open as the active project and the skill is under `.agents/skills/`.
- Users can verify discovery with `/skills` and explicitly invoke the skill with `$honestly`.
- This path is a Codex repository-discovery convention, not a requirement of the Agent Skills standard.
- Other hosts still require separate installation and smoke testing; no cross-host compatibility is implied.
- The move does not create memory, tool permissions, runtime enforcement, or a guarantee of behavioral improvement.
- A live Codex smoke test remains necessary before claiming verified Codex compatibility.

## References

- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI: Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk)
