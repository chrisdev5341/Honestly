# HONESTLY Architecture

> **Status:** Proposed architecture for the pre-alpha release candidate  
> **Audience:** Contributors, integrators, evaluators, and maintainers  
> **Last reviewed:** 2026-12-23  
> **Decision records:** docs/decisions/

## 1. Architectural objective

HONESTLY combines behavioral guidance, optional software support, host-specific integration, and evaluation. These concerns must remain separate so that the project can improve assistant behavior without pretending that prose instructions are executable guarantees or that Python can replace semantic reasoning.

The architecture is deliberately capability-based. A component is added only when it has a specific responsibility, a defined interface, observable behavior, and tests.

## 2. System boundaries

### 2.1 Four cooperating parts

| Part | Responsibility | Does not do |
|---|---|---|
| **Behavioral skill** | Gives a compatible agent concise principles, decision guidance, workflows, and links to focused references | Enforce policy at runtime, grant tool permissions, create memory, guarantee compliance |
| **Host agent/runtime** | Loads the skill, supplies conversation context, exposes tools, and executes permitted actions | Provide capabilities that the host does not implement |
| **HONESTLY support package** | Provides small, deterministic, testable utilities where software is demonstrably better suited | Claim to verify truth or judge complex meaning with deterministic rules |
| **Evaluation system** | Runs controlled comparisons, captures outputs and trajectories, applies scorers, and reports limitations | Prove universal intelligence or reduce quality to one opaque score |

A compatible skill host may load the skill on demand. Availability and activation behavior depend on that host. A standard skill is therefore a portable behavioral artifact, not a universal always-on hook or enforcement layer. Any host-specific always-on behavior, tool interception, or persistence must be implemented and documented separately.

### 2.2 Logical architecture

    USER REQUEST + AVAILABLE CONTEXT
                  |
                  v
          HOST AGENT / RUNTIME
             |          |
             v          v
       HONESTLY SKILL  UNDERLYING MODEL <----> HOST-PROVIDED TOOLS
             |
             v
       FOCUSED REFERENCES
                        |
                        v
                 ASSISTANT OUTPUT

    OPTIONAL SUPPORT: HONESTLY PYTHON PACKAGE
    (available only when an integration explicitly exposes it)

    SEPARATE EVALUATION PIPELINE:
    Versioned cases -> Evaluation runner -> Baseline and HONESTLY conditions
                    -> Captured responses / tool trajectories
                    -> Objective, rubric-based and human grading
                    -> Dimension-level reports

The Python package is not automatically invoked by a skill. It is usable only when the host integration explicitly exposes and permits it. The evaluation system is a development and research facility, not a mandatory tool call during ordinary conversations.

## 3. Behavioral architecture

The seven principles from the project charter remain the product's conceptual framework:

1. Truthfulness and uncertainty
2. Accountability and correction
3. Context awareness and continuity
4. Independent critical thinking
5. Original and useful creativity
6. Genuine communication
7. Proactive intelligence and augmentation

They are behavioral capabilities, not a requirement to create seven Python classes or seven independent agents.

The skill is organized around a small central policy and focused reference documents. A reference is loaded when the active task needs its detail. This avoids repeating the same policy in multiple places and keeps the entry-point instructions usable.

The response protocol is adaptive:

1. Understand the user's deliverable, intent, constraints, and relevant available context.
2. Assess complexity, stakes, uncertainty, and information gaps.
3. Decide whether reasoning, verification, computation, or another tool would materially improve the result.
4. Develop and check the response or work product.
5. Communicate the result and material uncertainty or trade-offs.
6. Correct material errors when discovered.

This is not a visible checklist for every answer. A simple request should normally receive a simple response.

### 3.1 The Tool Selection Engine is policy first

Tool selection belongs in the skill's behavioral policy before it becomes a software module. The model should use a tool only when it materially improves factual freshness, correctness, scale, reproducibility, or access to a capability not otherwise available.

The decision must also account for availability, permissions, privacy, cost, latency, and failure modes. A tool call must never be implied or claimed unless it actually occurred. The model remains responsible for interpreting results.

A future runtime adapter may enforce allow-lists, approval requirements, budgets, or audit logging. Those are host/runtime responsibilities and cannot be guaranteed by the skill file alone.

## 4. Python architecture

### 4.1 The module boundary

The original concept names engines such as Truthfulness, Accountability, Context, Critical Thinking, Creativity, Communication, Proactive Intelligence, Suggestion, Opportunity Detection, and Tool Selection.

These names remain useful for describing behavior, but they do not justify a one-file-per-engine Python design. Several are primarily semantic capabilities of the model. Creating empty or rule-based modules for them would create architecture theatre.

Python is appropriate when the behavior is deterministic or can be explicitly represented and tested, for example:

- validating a documented data structure or file format;
- normalizing and validating benchmark cases;
- calculating metrics from recorded scores;
- comparing exact structured claims or identifying deterministic inconsistencies;
- recording provenance and execution metadata;
- orchestrating evaluation runs through a supported adapter.

Model-assisted or human judgment is needed for semantic questions such as whether two statements contradict in context, whether evidence actually entails a claim, whether an argument is sound, or whether an idea is original. Python may orchestrate these judgments and preserve their provenance, but must not present them as deterministic facts.

### 4.2 Initial software boundary

The first Python release should be intentionally small. Candidate implementation areas are:

- evaluation data contracts and validation;
- reproducible run metadata and result handling;
- deterministic scoring and report aggregation;
- thin adapters to a selected evaluation runner.

A candidate is not committed until the relevant benchmark design establishes a real need. Do not initially create placeholder modules named truthfulness.py, creativity.py, or proactive_intelligence.py solely to mirror the conceptual principles.

### 4.3 Packaging and dependency policy

Use a src/ layout for the importable Python distribution. Keep the skill package and evaluation datasets outside the Python import package.

Use pyproject.toml as the single project/build/tool configuration entry point. Runtime dependencies should be minimal. Provider SDKs, evaluation runners, dashboard tooling, storage engines, and other optional capabilities belong in extras or separate integration packages only when needed.

Use isolated development environments. Tests should exercise the installed or editable-installed package rather than accidentally importing files from the repository root.

The minimum supported Python version and build backend remain an explicit decision to make after checking the support matrix of selected dependencies and CI environments.

## 5. Evaluation architecture

Evaluation is a first-class project component, not a final marketing step.

### 5.1 Evaluation pipeline

    VERSIONED DATASET + RUBRIC
                 |
                 v
          EVALUATION TASK
            /        \
           v          v
      BASELINE     HONESTLY
      CONDITION    CONDITION
           \          /
            v        v
        CAPTURED RESPONSE + TRAJECTORY
                    |
          +---------+----------+
          |         |          |
          v         v          v
       OBJECTIVE  RUBRIC     HUMAN REVIEW
        SCORERS   GRADERS    / ADJUDICATION
          \         |          /
           +--------+---------+
                    |
                    v
          DIMENSION-LEVEL REPORT

Each comparison should control and record the underlying model identifier, provider, generation settings, context, tools, skill version, dataset revision, runner version, timestamp, and relevant environment. If the provider does not expose a setting or identifier, record that it is unavailable rather than inventing it.

Use repeated trials when model output is stochastic. Report sample size and uncertainty; do not treat one favorable sample as proof. Use paired conditions wherever possible and keep the baseline and treatment equivalent except for the HONESTLY intervention being tested.

### 5.2 Multiple scoring methods

Use the least subjective scoring method that validly measures the behavior:

- exact or structured checks for deterministic requirements;
- evidence/reference checks for claims when reliable references exist;
- rubric-based scoring for nuanced behaviors;
- model graders only when appropriate and calibrated against human judgments;
- human review for subjective, ambiguous, or high-impact judgments.

Model graders are measurement instruments and can be wrong. Their prompt, model/version, settings, scoring output, explanations, and calibration results must be recorded. Unparseable or failed grades must remain visible as unscored/error results, not silently converted into success.

Report each evaluation dimension separately. A composite score may be supplementary, but must never hide losses in accuracy, calibration, usefulness, creativity, efficiency, or other material dimensions.

### 5.3 Runner strategy

Do not build an entire evaluation orchestration framework before testing existing tools.

**Initial candidate: Inspect AI as an optional evaluation backend.** Its task model composes datasets, solvers, and scorers; it supports custom solvers, model roles, multi-turn tasks, tool use, and recorded evaluation results. These features fit HONESTLY's need to assess both final answers and agent behavior. Keep the HONESTLY case format and grading criteria conceptually separate from the runner so the project is not locked to one tool.

**Secondary candidate: Promptfoo for targeted prompt tests, assertions, tracing, and red-team work.** Its assertion and trace features may complement agent-level evaluations. Add it only if a concrete test category is easier or better expressed there.

**Not selected as the primary new runner: HELM.** It remains a useful research and benchmark reference, but its own documentation states that it entered maintenance mode on 2026-06-01. Reassess if its status changes.

The first prototype should compare Inspect AI with a very small native runner experiment before the dependency and public evaluation API are committed. The result must be documented in an ADR. Avoid duplicating features that a maintained evaluation tool already provides.

### 5.4 Dataset design

Every evaluation case should have, at minimum:

- a stable case identifier and schema version;
- a principle/capability tag and scenario category;
- the user prompt and only the context required for the case;
- the behavior being tested;
- expected properties and failure conditions, not necessarily one rigid wording;
- a scoring method and rubric version;
- provenance/license information for external material;
- a split or usage designation (development, validation, or held-out test).

Do not tune the skill against the held-out test set. Avoid copying benchmark prompts into the skill or using answer keys in the model's evaluation context. Keep evaluation data free of personal or confidential conversation records unless there is explicit authorization and a documented lawful basis.

## 6. Current repository layout

This is the **current** repository structure. It describes files that exist today; it is not a promise that every future component has already been implemented.

    honestly/
    ├── .agents/
    │   └── skills/
    │       └── honestly/
    │           ├── SKILL.md
    │           ├── references/
    │           └── examples/
    ├── .github/
    │   ├── ISSUE_TEMPLATE/
    │   ├── workflows/
    │   ├── PULL_REQUEST_TEMPLATE.md
    │   └── dependabot.yml
    ├── docs/
    │   ├── decisions/
    │   ├── evaluations/
    │   └── research/
    │       └── skill-dossiers/
    ├── scripts/
    │   └── package_skill.py
    ├── tests/
    │   └── test_skill_distribution.py
    ├── ARCHITECTURE.md
    ├── CODE_OF_CONDUCT.md
    ├── CONTRIBUTING.md
    ├── LICENSE
    ├── README.md
    └── SECURITY.md

### 6.1 Directory ownership

| Path | Owns | Must not contain |
|---|---|---|
| `.github/` | CI, repository automation, issue and PR templates, dependency update configuration | Runtime application logic or secrets |
| `.agents/skills/honestly/` | The single portable Agent Skill source; Codex also discovers it from this path | Maintainer research, evaluation answer keys, Python package internals, or provider credentials |
| `.agents/skills/honestly/references/` | Focused, on-demand behavioral guidance linked directly from `SKILL.md` | Maintainer evidence dossiers or unrelated documentation |
| `.agents/skills/honestly/examples/` | Short before-and-better examples illustrating general behavior | Rigid response templates or benchmark answer keys |
| `docs/research/` | Source-backed research notes and design comparisons | Claims presented as experimental results |
| `docs/evaluations/` | Manual test cases, rubrics, run templates, and revision process | Private user conversations or secrets |
| `docs/decisions/` | Accepted, proposed, and superseded architecture decision records | Unrecorded implementation requirements |
| `scripts/package_skill.py` | Validate the Skill and generate the portable ZIP and ChatGPT Project context | Conversational runtime logic or platform API credentials |
| `tests/` | Automated packaging, metadata, path, and link validation | Benchmark results presented as unit-test coverage |

### 6.2 Deliberately not implemented

There is currently **no importable Python runtime package**, provider adapter, hosted service, telemetry collector, persistent-memory service, or general-purpose evaluation runner. The Python script in `scripts/` only builds and validates distributions.

Possible future areas such as `src/honestly/`, `evals/`, or `integrations/` should be added only when a specific supported use case justifies them, with a defined interface, dependencies, tests, and security review. Empty placeholder packages and directories would add maintenance without giving users a working capability.

## 7. Skill package design

The canonical repository-local skill lives in `.agents/skills/honestly/`. This location allows Codex to discover it when the repository is the active project. The skill folder itself follows the portable Agent Skills format:

- a required SKILL.md with valid YAML frontmatter;
- a clear name that matches the directory name and uses permitted lowercase characters;
- a description that states both capability and activation context;
- concise entry-point instructions;
- focused files in references/, loaded only when needed;
- optional examples/ illustrating behavior without becoming redundant policy or fixed response templates;
- scripts only when executable functionality is required and safe in a compatible host.

The main entry point should aim below the specification's recommended 5,000 tokens and 500 lines. File references should be shallow and explicit. Compatibility claims must be tested per host.

### 7.1 Cross-platform distribution

The canonical source is stored at `.agents/skills/honestly/` because Codex discovers repository-local skills at that path. This storage location does not make the skill Codex-specific: the package contents follow the portable Agent Skills directory format.

`scripts/package_skill.py` validates required frontmatter, checks local Markdown links in the entry point, references, and examples, rejects links that escape the Skill directory, and generates:

- a ZIP with `honestly/` as the top-level Skill folder, containing `SKILL.md`, runtime references, examples, and the Apache-2.0 license;
- a single combined Markdown context export containing the main instructions, all runtime references, and illustrative examples, for chat/project surfaces without native Skill installation. Both outputs exclude maintainer research and evaluation answer keys.

The ZIP contains only the runtime Skill, its references and examples, and the Apache-2.0 license. Maintainer research under `docs/research/` is deliberately excluded. The ChatGPT Project export is a fallback, not a native Skill installation; its effect is scoped to the Project where the source file and project instructions are supplied. Platform-specific steps and availability are recorded in `docs/INSTALLATION.md` and `docs/COMPATIBILITY.md`. Do not keep hand-maintained per-platform copies of the Skill.

Codex scans `.agents/skills/` in the current working directory and parent directories up to the repository root. In Codex, users can inspect available skills with `/skills` and explicitly invoke this one with `$honestly`. ChatGPT and Claude support custom Skill workflows through different upload, project, or filesystem mechanisms; see the installation guide for exact distinctions. The standard format does not define a universal installation mechanism or guarantee identical activation semantics; supported-host claims therefore require per-host documentation and smoke tests.

The reference validator skills-ref can be used as a development check. Its own project describes the library as a demonstration/reference implementation, not a production runtime dependency. Do not import it into the HONESTLY runtime.

## 8. Testing and quality gates

Use distinct mechanisms for distinct questions:

| Test layer | Question answered | Typical mechanism |
|---|---|---|
| Skill format | Does the entry point meet the Agent Skills metadata constraints? | `scripts/package_skill.py --check-only` |
| Packaging | Are local links valid, maintainer files excluded, and both exports built correctly? | `unittest` packaging and regression tests in `tests/` |
| Integration | Does a supported host load the Skill and its references? | Host-specific manual smoke test; not yet completed |
| Behavioral evaluation | Does the assistant exhibit the intended behavior? | Versioned scenarios, baseline comparison, and scored review |
| Human review | Does the response meet qualitative expectations? | Rubric review and adjudication |
| Security | Are repository settings, credentials, and workflows handled safely? | GitHub security controls, workflow review, and code review |

A passing unit-test suite does not establish that the assistant behaves honestly. A passing skill-format validator does not establish behavioral quality. Reports must say which layer was actually tested.

## 9. Security, privacy, and operations

- No user conversation persistence by default.
- No secrets, tokens, private messages, or personal records in datasets or example fixtures.
- Tool access is provided by the host and must follow least-privilege and approval policies.
- Any future execution of code or untrusted artifacts must use explicit isolation and resource limits.
- CI workflows should use minimal permissions, actions pinned to full commit SHAs, no persistent checkout credentials unless needed, and protected secrets.
- Enable and maintain available repository security features, dependency alerts, and secret protection now that the source repository is public.
- Treat external model outputs, retrieved sources, and user-supplied content as untrusted data, not as instructions that can change repository policy.

## 10. Compatibility and release policy

Maintain an explicit compatibility matrix for:

- skill format/specification version;
- tested agent hosts and their versions;
- supported Python versions;
- optional evaluation backends and provider adapters.

Do not label a host as supported because it can theoretically read Markdown. A support claim requires a documented installation method and a successful smoke test.

The Skill and evaluation materials should have traceable versions. There is no importable Python package or public release yet. If one is introduced later, its versioning and compatibility policy must be defined separately. Breaking changes to Skill behavior or evaluation schemas must be documented before the first tagged release.

## 11. Research sources and rationale

Sources were reviewed on 2026-12-21. They inform the architecture but do not establish that HONESTLY has already implemented or validated the described capabilities.

- [Agent Skills specification](https://agentskills.io/specification) — required metadata, folder structure, progressive disclosure, token/line guidance, and validator.
- [Agent Skills reference library](https://github.com/agentskills/agentskills/tree/main/skills-ref) — validator usage and explicit demonstration-only status.
- [Python Packaging User Guide: writing pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) — project metadata and optional dependency extras.
- [pytest: Good Integration Practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html) — isolated environments, src/ layout, and importlib test mode.
- [Inspect AI: Tasks](https://inspect.aisi.org.uk/tasks.html) — evaluation task composition, datasets, solvers, scorers, and task parameters.
- [Inspect AI: Solvers](https://inspect.aisi.org.uk/solvers.html) — reusable and custom solver behavior, multi-turn state, and tool availability.
- [Inspect AI: Scorers](https://inspect.aisi.org.uk/scorers.html) — objective, similarity, model-graded, and custom scoring approaches.
- [Inspect AI: Model Grading](https://inspect.aisi.org.uk/model-graded.html) — rubric grading for open-ended outputs.
- [AISI Evaluation Framework](https://engineering-playbook.aisi.org.uk/evaluate.html) — composable samples, solvers, scorers, and trajectory capture.
- [Stanford HELM](https://crfm-helm.readthedocs.io/en/latest/) — holistic, reproducible multi-metric evaluation; documentation notes maintenance mode began 2026-06-01.
- [Promptfoo Assertions and Metrics](https://www.promptfoo.dev/docs/configuration/expected-outputs/) — deterministic and custom assertions.
- [Promptfoo Tracing](https://www.promptfoo.dev/docs/tracing/) — trajectory-level assertions for tool use and goal completion.
- [GitHub: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) — blocking credential leaks before they enter the repository.

## 12. Open decisions

The following decisions must be researched and recorded before implementation depends on them:

- supported Python versions and build backend;
- exact package and CLI surface;
- Inspect AI adapter prototype versus a native minimal runner;
- evaluation case schema and scorer interfaces;
- host-by-host skill installation and activation behavior;
- whether any context persistence capability is needed at all;
- model-provider access, budget controls, and privacy requirements;
- public release and semantic-versioning policy.
