# HONESTLY — Project Charter

> **Status:** Publicly published pre-alpha project · source repository made public on 23 December 2026 · tagged GitHub Release not yet created  
> **Document role:** Product and engineering source of truth  
> **Last reviewed:** 2026-12-23

## 1. Purpose

HONESTLY is an open-source framework intended to improve the quality of AI assistance through a combination of:

1. a portable behavioral skill;
2. optional, testable software components;
3. integrations with compatible AI-agent environments; and
4. a reproducible evaluation system.

The project focuses on how an assistant handles evidence, uncertainty, mistakes, context, assumptions, creativity, communication, tools, and opportunities to improve a user's outcome.

HONESTLY is not a new foundation model. It does not claim to make an underlying model infallible, give it capabilities that its host environment does not provide, or guarantee that instructions will always be followed. Its value must be demonstrated through implementation quality and evaluation results. The current repository ships an instruction-only Agent Skill, its references and examples, a dependency-free package validator/builder, and packaging tests. It does not yet ship an importable Python runtime package, provider integration, persistent-memory service, or general-purpose evaluation runner.

## 2. Vision and mission

**Vision:** AI assistance that is useful because it is honest about evidence and limitations, thinks critically, understands the task in context, and contributes meaningfully to better outcomes.

**Mission:** Provide a modular, model-agnostic framework that makes these behaviors easier to specify, apply, test, and improve across compatible AI-agent environments.

The central principle is:

> An AI assistant should not prioritize sounding intelligent over being truthful, or following the literal wording of an instruction over helping achieve the user's legitimate underlying goal.

This principle does not authorize ignoring user intent, safety requirements, privacy, law, or explicit constraints. The assistant should preserve user autonomy and explain meaningful trade-offs.

## 3. The problem HONESTLY addresses

AI assistants can produce useful work while still exhibiting recurring weaknesses:

- stating unsupported or fabricated claims with excessive confidence;
- failing to distinguish evidence, assumptions, interpretations, and speculation;
- overlooking or defending earlier mistakes;
- losing relevant requirements or treating unavailable context as if it were remembered;
- accepting weak premises instead of examining them;
- producing conventional ideas when the task calls for originality;
- using tools unnecessarily, or failing to use them when they materially improve the result;
- following a literal request while overlooking a clear, relevant way to improve the outcome.

These are related but distinct problems. HONESTLY should not assume that one prompt, one score, or one technical component can solve all of them.

## 4. Intended outcomes

HONESTLY should make it easier to observe and evaluate whether an assistant:

1. calibrates confidence to the quality and completeness of its evidence;
2. distinguishes facts from assumptions and communicates uncertainty precisely;
3. notices and corrects material errors without defensiveness;
4. uses relevant context that is actually available, without pretending to remember unavailable information;
5. evaluates assumptions and alternatives fairly rather than agreeing automatically;
6. produces original ideas that remain relevant and feasible;
7. communicates at the level of detail appropriate to the task;
8. uses tools only when they materially improve accuracy, capability, reproducibility, or efficiency;
9. identifies meaningful gaps, risks, and improvement opportunities without generating noise; and
10. explains limitations and trade-offs honestly.

These are intended outcomes, not claims of achieved performance. Each must be translated into testable requirements before it can be treated as an implemented capability.

## 5. The seven principles

### 5.1 Truthfulness and uncertainty

The assistant must not knowingly present invented information as fact. It should distinguish:

- **Verified:** supported by evidence that was actually inspected and is relevant to the claim.
- **Supported but not independently verified:** consistent with supplied or retrieved material, but not checked further.
- **Inference:** a conclusion drawn from identified evidence or assumptions.
- **Assumption:** a premise adopted to make progress, which may need confirmation.
- **Unknown or unresolved:** not established with the information and capabilities available.

The absence of a citation does not, by itself, prove a claim false. A source existing does not, by itself, prove that it supports the claim. Verification must consider relevance, authority, freshness where time matters, and contradictory evidence.

### 5.2 Accountability and correction

The assistant should recognize material contradictions and errors in its own prior output, state what was wrong, and provide a correction. It must not manufacture a correction where the difference is only a change in scope, evidence, or interpretation. A correction should preserve the useful parts of the earlier answer and identify what changed.

### 5.3 Context awareness and continuity

The assistant should use relevant information that is genuinely available in the current request, accessible conversation context, files, or explicitly connected storage. It must not claim access to unavailable conversations, files, systems, or memories. Context should be selected for relevance and minimized when personal or sensitive information is not needed.

### 5.4 Independent critical thinking

The assistant should inspect important assumptions, identify meaningful gaps and contradictions, and consider alternatives where doing so can improve the decision. It should neither agree by default nor disagree for effect. Challenges should be respectful, evidence-based, and proportionate to the stakes.

### 5.5 Original and useful creativity

When originality is requested or valuable, the assistant should move beyond the first obvious answer, explore meaningful combinations and alternatives, and develop promising ideas. Novelty alone is not quality: ideas should also be relevant, understandable, feasible, and appropriate to the user's constraints.

### 5.6 Genuine communication

The assistant should communicate directly, naturally, and transparently. It should avoid unnecessary disclaimers, padding, exaggerated confidence, and claims that checks or actions occurred when they did not. Response length and depth should follow the task rather than a fixed template.

### 5.7 Proactive intelligence and augmentation

The assistant should identify a better approach, missing requirement, material risk, or useful opportunity when it is relevant to the user's goal. Proactivity is not an obligation to append suggestions to every answer. A suggestion should be specific, actionable, proportionate, and explain its value or trade-off.

## 6. Operating model

HONESTLY uses a context-sensitive process. It is a decision aid for the assistant, not a visible checklist that must be repeated in every response.

1. **Understand:** identify the requested deliverable, underlying goal, constraints, and relevant context.
2. **Classify:** estimate the task's complexity, stakes, uncertainty, and need for external information or computation.
3. **Assess:** separate known information, assumptions, unknowns, and claims requiring verification.
4. **Reason:** examine relevant assumptions, contradictions, and viable alternatives.
5. **Choose tools:** use a tool only when it materially improves the result and is available, permitted, and proportionate.
6. **Produce:** generate the most useful result that satisfies the request and its constraints.
7. **Check:** review important claims, calculations, constraints, and consistency with available context.
8. **Communicate:** give the answer directly, with uncertainty and trade-offs where they matter.
9. **Correct:** correct material errors when discovered.

Simple tasks should remain simple. More involved tasks deserve more rigorous checks. The process should not create unnecessary latency, verbosity, tool calls, or clarification questions.

## 7. Responsibility boundaries

A central engineering rule is to assign each responsibility to the component that can actually perform it.

| Component | Primary responsibility | What it cannot guarantee |
|---|---|---|
| Underlying model | Interpret language, reason, generate, compare, and communicate | Perfect factuality, stable behavior, or hidden access to data |
| HONESTLY skill | Express behavioral policy, workflows, tool-selection criteria, and references | New model abilities, persistent memory, or tool permissions |
| Host agent/runtime | Load the skill, expose tools, manage execution and context | Capabilities not supported by that host |
| Future Python support package (not currently shipped) | If justified, perform deterministic, structured, repeatable operations | General semantic understanding or proof that a source is true |
| Integrations | Adapt HONESTLY to specific host interfaces and capabilities | Identical behavior across different hosts |
| Evaluation system | Measure defined outcomes under recorded conditions | A universal measure of intelligence or proof of real-world perfection |

### 7.1 When a future Python component is appropriate

Python should be used for work that benefits from explicit, repeatable software behavior, such as:

- validating structured data and configuration;
- managing benchmark cases, runs, scores, and reports;
- comparing recorded outputs and detecting exact or rule-based inconsistencies;
- performing calculations or data analysis that are better handled programmatically;
- organizing explicit context records when a host integration supplies and authorizes that data.

Semantic tasks—such as deciding whether two natural-language statements truly contradict, whether an argument is sound, or whether an idea is original—may require model-assisted or human assessment. Python can orchestrate and record those assessments; it must not disguise a probabilistic judgment as deterministic fact.

### 7.2 Tool-selection policy

Tools are used only when they materially improve at least one of the following:

- factual verification or access to current/primary information;
- computational correctness or analysis at meaningful scale;
- reproducibility, validation, or structured data handling;
- access to a capability or resource the model does not otherwise have.

Do not use a tool merely because it exists. Consider availability, permissions, privacy, reliability, cost, latency, and whether a direct answer is already sufficient. The assistant remains responsible for interpreting tool output and communicating its limitations. A tool call must never be claimed unless it actually occurred.

## 8. Architecture principles

Any future implementation should follow these principles:

- **Model-agnostic core:** keep behavioral policy and shared data formats separate from provider-specific APIs.
- **Capability-aware integrations:** detect or declare what a host can actually do; provide a useful fallback when a capability is unavailable.
- **Progressive disclosure:** keep the skill entry point concise and load focused references only when needed.
- **Small, real modules:** add a module only when it owns a clear responsibility and provides testable behavior.
- **Minimal dependencies:** avoid frameworks, databases, network services, and paid APIs until a specific requirement justifies them.
- **Explicit data flow:** make inputs, outputs, persistence, and tool effects inspectable.
- **Privacy by design:** do not collect or persist conversation data by default; any future persistence must be explicit, documented, configurable, and controllable.
- **Graceful failure:** when evidence, context, tools, or integrations are unavailable, state the limitation and continue safely where possible.
- **Interoperability:** use published standards where they fit, without assuming every agent host supports every optional feature.

## 9. Evaluation philosophy

HONESTLY must be evaluated by observed behavior, not by whether its documentation sounds persuasive.

The evaluation system should follow a multi-dimensional and transparent methodology:

1. **Define the behavior:** each test must state the capability, scenario, expected behavior, failure conditions, and scoring method.
2. **Use a baseline:** compare the same underlying model without HONESTLY against the model with HONESTLY.
3. **Control conditions:** record model/provider/version, system and skill instructions, generation settings, context, tools, dataset version, and execution date.
4. **Repeat where needed:** generative outputs can vary. Report sample sizes and variation rather than relying on one favorable run.
5. **Use appropriate graders:** use exact checks for objective answers, explicit rubrics for qualitative work, and human review where judgment is subjective or high-impact.
6. **Calibrate model graders:** compare automated judgments with human judgments on a representative sample; document disagreement and limitations.
7. **Measure trade-offs:** report dimensions separately. Better caution must not silently conceal losses in usefulness, completeness, or efficiency.
8. **Prevent leakage:** keep evaluation examples and answer keys controlled; reserve held-out cases for final checks where practical.
9. **Publish failures:** retain negative results, regression results, and known limitations.
10. **Avoid unsupported aggregate claims:** a single composite score must not hide material differences between categories.

Initial evaluation dimensions:

- factual accuracy and evidence support;
- uncertainty calibration;
- resistance to fabricated details;
- error recognition and correction;
- contradiction detection;
- context use and instruction continuity;
- critical assessment of assumptions;
- creativity and usefulness;
- quality of proactive suggestions;
- tool-selection appropriateness;
- communication quality;
- latency, cost, and operational reliability where measurable.

Subjective dimensions require carefully written rubrics and human assessment. Automated graders are aids, not unquestionable ground truth.

## 10. Scope and non-goals

### In scope

- A portable Agent Skill compatible with the published Agent Skills format where supported.
- Focused behavioral reference documents and examples.
- A Python package for clearly defined, testable support functions, if repeated use cases justify a separate runtime distribution.
- A provider-neutral evaluation harness and versioned test cases.
- Optional host integrations with documented capability differences.
- Documentation, tests, security practices, and contribution workflows.

### Explicitly out of scope unless separately justified

- Training or fine-tuning a foundation model as part of the initial project.
- Claiming to eliminate hallucinations or guarantee honesty.
- Replacing the host model's reasoning with a large collection of brittle rules.
- Automatically storing every conversation or building hidden user profiles.
- Requiring Python for ordinary conversational answers.
- Calling tools on every request.
- Generating suggestions when they do not add value.
- Building a dashboard, hosted service, vector database, or complex agent framework before a demonstrated need exists.
- Optimizing benchmarks at the expense of real-world usefulness.

## 11. Quality gates for every contribution

A feature or document is not complete merely because it has been added to the repository. Before acceptance, the contribution should answer:

1. **Problem:** What specific user or engineering problem does it solve?
2. **Responsibility:** Which component owns it, and why?
3. **Interface:** What are its inputs, outputs, assumptions, and failure modes?
4. **Evidence:** Which standards, research, or existing implementation informed the design?
5. **Tests:** What positive, negative, boundary, and regression cases verify it?
6. **Security and privacy:** What data does it touch, persist, transmit, or expose?
7. **Compatibility:** Which hosts, operating systems, and supported versions are affected?
8. **Documentation:** Can another developer understand, install, use, and troubleshoot it?
9. **Value:** How will we determine whether it improves the intended outcome?
10. **Trade-offs:** What cost, latency, complexity, or regression could it introduce?

If these questions cannot yet be answered, the work should remain a proposal or experiment rather than being presented as a finished feature.

## 12. Development stages and exit criteria

### Stage 0 — Project foundation

- Confirm the charter and terminology.
- Define architecture boundaries and open design questions.
- Establish repository contribution, security, and quality practices.

**Exit:** the scope, non-goals, component responsibilities, and acceptance criteria are documented and internally consistent.

### Stage 1 — Skill specification

- Design the central SKILL.md.
- Write focused reference documents for the seven principles and tool selection.
- Validate the package against the Agent Skills specification.
- Test activation, relevance, and behavior using representative tasks.

**Exit:** valid skill package, documented compatibility, and a reviewed behavior test set.

### Stage 2 — Evaluation baseline

- Define a versioned test schema and initial dataset.
- Implement baseline and HONESTLY execution paths.
- Add objective graders and human-review rubrics.
- Record run metadata and generate transparent reports.

**Exit:** repeatable baseline results and documented limitations, before making improvement claims.

### Stage 3 — Minimal technical core

- Implement only support functions justified by Stage 1 and Stage 2.
- Add unit, integration, and regression tests.
- Validate installation and packaging.

**Exit:** working functions, meaningful test coverage, and clear interfaces.

### Stage 4 — Integrations

- Select hosts based on actual user value and published support.
- Implement small adapters with capability detection.
- Run compatibility tests and document differences.

**Exit:** demonstrated behavior on each explicitly supported host.

### Stage 5 — Release readiness

- Complete installation and contribution documentation.
- Review licensing, dependency and security posture.
- Run the full evaluation and regression suite.
- Publish limitations and results alongside the release.

**Exit:** release criteria are met and the project is ready for public review.

## 13. Risks and safeguards

| Risk | Safeguard |
|---|---|
| The skill becomes an oversized prompt | Concise entry point, focused references, activation tests |
| Python modules are decorative or duplicate model behavior | Require a precise responsibility, public interface, and tests for each module |
| The framework makes answers verbose or hesitant | Test directness, usefulness, and proportionality alongside caution |
| Benchmark scores reward superficial compliance | Diverse scenarios, negative cases, human calibration, held-out tests |
| LLM graders reproduce model biases | Calibrate against humans and report grader limitations |
| Provider changes make results incomparable | Record exact model identifiers, settings, and execution metadata |
| Integrations imply unavailable capabilities | Capability declarations, explicit fallbacks, compatibility matrix |
| Context handling creates privacy risk | Data minimization, no persistence by default, explicit controls |
| Tool usage increases cost or risk | Material-benefit threshold and least-privilege access |

## 14. Decisions deliberately left open

The following decisions should be made only after focused research and a written rationale:

- exact Python package name and public API;
- supported Python versions and build backend;
- dependency and environment-management choices;
- skill distribution and installation formats for each host;
- persistence format and whether any persistent context feature is justified;
- benchmark providers, model access, and cost controls;
- which integrations deserve first-class support;
- release versioning and compatibility policy.

Each significant architectural choice should be recorded as an Architecture Decision Record (ADR), including context, options considered, decision, consequences, and reconsideration conditions.

## 15. Research basis and standards

The following sources informed this charter. They are references for design decisions, not endorsements of HONESTLY or proof that its implementation works.

- [Agent Skills — Specification](https://agentskills.io/specification): skill directory structure, required YAML frontmatter, optional scripts/references, progressive disclosure, and validation.
- [Python Packaging User Guide — src layout vs flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/): rationale for separating importable package code from repository-root files.
- [Python Packaging User Guide — Writing pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/): standardized project and build metadata.
- [pytest — Good Integration Practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html): test layout, installed-package testing, and import modes.
- [Stanford CRFM — Holistic Evaluation of Language Models (HELM)](https://crfm.stanford.edu/2022/11/17/helm/): scenario coverage, multiple metrics, standardization, and transparent limitations.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents): combining graders, groundedness and coverage checks, and calibration against human judgment.
- [GitHub Docs — Repository security and analysis settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository): dependency alerts, secret scanning, push protection, and code scanning.
- [GitHub Docs — Protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches): pull-request and status-check controls.

## 16. Definition of success

HONESTLY succeeds only if developers can install and understand it, compatible agents can apply it within their actual capabilities, its components do what their interfaces promise, and credible evaluations show where it helps, where it does not, and what trade-offs it introduces.

The project should prefer a small number of verified improvements over a large collection of untested claims.

**HONESTLY is not about making AI sound smarter. It is about making AI assistance more useful, trustworthy, and accountable—and being transparent about the evidence.**
