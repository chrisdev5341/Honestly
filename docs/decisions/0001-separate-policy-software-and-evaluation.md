# ADR 0001: Separate behavioral policy, software support, and evaluation

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decision owners:** HONESTLY maintainers
- **Related documents:** PROJECT_CHARTER.md, ARCHITECTURE.md

## Context

The original HONESTLY proposal describes seven behavioral principles and several named engines, including Truthfulness, Accountability, Context, Critical Thinking, Creativity, Communication, Proactive Intelligence, Suggestion, Opportunity Detection, and Tool Selection. It proposes a reusable Agent Skill, Python modules, integrations, and an evaluation engine.

The proposal correctly identifies that not every responsibility belongs in Python. However, a one-module-per-engine repository could encourage empty modules or deterministic code that falsely implies it can solve semantic problems such as truth verification, reasoning quality, or originality.

The project also needs a distributable skill format, a maintainable Python package, versioned evaluation data, and host integrations without assuming every agent environment has the same capabilities.

Research reviewed:

- The Agent Skills specification defines a portable skill folder with a required SKILL.md, optional references/scripts/assets, and progressive disclosure. It does not define a universal runtime hook or universal installation mechanism.
- Python Packaging and pytest guidance supports using pyproject.toml and a src layout for an importable package, with tests separated from package source and executed in an isolated environment.
- Inspect AI provides composable evaluation tasks built from datasets, solvers, and scorers, including custom agent/tool workflows.
- Promptfoo provides assertions and tracing that may complement targeted prompt or trajectory tests.
- Stanford HELM remains a useful research reference, but its documentation states that it entered maintenance mode on 2026-06-01.
- The Agent Skills skills-ref repository describes its validator as a reference/demonstration library, not a production runtime dependency.

## Decision

Adopt a layered, capability-based repository structure:

1. **Portable behavioral skill:** store the agent-facing package in skills/honestly/. Keep its SKILL.md concise and place focused, on-demand guidance in references/.
2. **Python distribution:** use src/honestly/ for importable code. Implement only deterministic or explicitly orchestrated functions with testable interfaces. Do not create a Python module merely to mirror each behavioral principle.
3. **Evaluation assets:** store versioned datasets, task definitions, rubrics, and configurations under evals/. Keep evaluation implementation code within the Python package where appropriate.
4. **Documentation and governance:** record system boundaries in ARCHITECTURE.md and material design choices in docs/decisions/.
5. **Host integrations:** add adapters only for environments that have a documented installation method and pass a real smoke test. Never assume that a standard skill provides always-on enforcement, memory, or tool permissions.
6. **No implicit memory:** do not persist user conversations or build user profiles by default. Any future stateful feature requires a separate design, explicit controls, minimization, and documented retention behavior.
7. **Evaluation runner:** prototype Inspect AI as the leading optional evaluation backend. Compare it with a very small native runner experiment before making it a required dependency or a stable public API. Keep HONESTLY's scenario definitions and rubrics separable from the runner. Consider Promptfoo for specific complementary trace/assertion/red-team scenarios. Do not select HELM as the primary new runner while its documented status is maintenance mode.

## Repository shape

    honestly/
    ├── .github/
    ├── docs/
    │   ├── decisions/
    │   ├── research/
    │   ├── development/
    │   └── limitations/
    ├── skills/
    │   └── honestly/
    │       ├── SKILL.md
    │       ├── references/
    │       └── examples/
    ├── src/
    │   └── honestly/
    │       └── evaluation/
    ├── evals/
    │   ├── datasets/
    │   ├── tasks/
    │   ├── rubrics/
    │   └── configs/
    ├── integrations/
    ├── tests/
    │   ├── unit/
    │   ├── integration/
    │   └── skill/
    ├── ARCHITECTURE.md
    ├── README.md
    ├── CONTRIBUTING.md
    ├── SECURITY.md
    ├── CHANGELOG.md
    ├── LICENSE
    └── pyproject.toml

Directories should be created when their first useful contents are ready, not as empty placeholders.

## Alternatives considered

### A. One large prompt or skill file

Rejected. It would be difficult to maintain, test, and selectively load. It would also blur model behavior with host-specific capabilities.

### B. One Python module per principle/engine

Rejected as a default. Many principles describe semantic behavior that is primarily performed by the model. A module is justified only when it owns a real and testable software responsibility.

### C. Build a full custom evaluation framework immediately

Rejected for the initial stage. A bespoke runner would create maintenance and provider-integration work before the project's evaluation requirements are understood. Existing tools should be prototyped first.

### D. Make Inspect AI a mandatory runtime dependency

Rejected. Evaluation is a development capability, not a requirement for using the behavioral skill. The backend should be optional and replaceable.

### E. Store persistent context in SQLite from the beginning

Deferred. The original proposal mentions SQLite, but persistent conversation context introduces privacy, retention, conflict-resolution, and lifecycle requirements. The project must first prove that a persistent store is necessary and define exactly what data it holds.

### F. Put every integration in the first release

Rejected. An integration is not complete because a folder exists. Each host has different skill discovery, activation, tool, permission, and state semantics. Support must be earned by a smoke test and documented compatibility statement.

## Consequences

### Positive

- Clear ownership between model behavior, host runtime, Python, and evaluation.
- Less duplicated logic and fewer decorative modules.
- Smaller dependency surface and fewer premature infrastructure decisions.
- Evaluation can compare approaches without tying the behavioral policy to one runner.
- Explicit limits reduce claims that the implementation cannot support.

### Costs and trade-offs

- The initial implementation may appear smaller than the original proposed module list.
- Some intended behaviors cannot be enforced by a portable skill and will vary across hosts.
- A runner prototype and integration smoke tests add work before a public compatibility claim.
- The team must maintain clear evaluation metadata and separate human judgments from deterministic checks.

## Revisit when

Reconsider this decision if:

- a host requires a different skill/package structure;
- a concrete deterministic use case justifies a new Python component;
- a native evaluation prototype materially outperforms or simplifies the Inspect-based path;
- persistence is necessary for a documented use case and privacy controls are specified;
- a supported host provides enforcement or state primitives that change the integration boundary;
- the Agent Skills specification changes in a way that affects compatibility.

## Research references

- [Agent Skills specification](https://agentskills.io/specification)
- [Agent Skills skills-ref README](https://github.com/agentskills/agentskills/tree/main/skills-ref)
- [Python Packaging User Guide: pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [pytest: Good Integration Practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html)
- [Inspect AI: Tasks](https://inspect.aisi.org.uk/tasks.html)
- [Inspect AI: Solvers](https://inspect.aisi.org.uk/solvers.html)
- [Inspect AI: Scorers](https://inspect.aisi.org.uk/scorers.html)
- [Promptfoo: Assertions and metrics](https://www.promptfoo.dev/docs/configuration/expected-outputs/)
- [Promptfoo: Tracing](https://www.promptfoo.dev/docs/tracing/)
- [Stanford HELM documentation and maintenance notice](https://crfm-helm.readthedocs.io/en/latest/)
- [AISI Evaluation Framework](https://engineering-playbook.aisi.org.uk/evaluate.html)
