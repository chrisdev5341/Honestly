# Evaluation results and skill revision process

## Purpose

Manual A/B answers are evidence for improving HONESTLY. They should inform repository changes, but a single answer must not trigger an automatic rewrite of the skill. The goal is to fix real, repeatable behavioral weaknesses without overfitting to a particular test prompt or making other principles worse.

## What to preserve for each run

Record the minimum information required to interpret the comparison:

- evaluation case ID and dataset version;
- date/time and host (for example ChatGPT Project);
- model name/version as displayed, or "not displayed";
- reasoning setting as displayed, or "not displayed";
- tool availability and any tools actually used;
- skill/package version and whether the skill was confirmed loaded;
- complete baseline and HONESTLY responses, when safe and approved to retain;
- human score by dimension, critical failures, and a concise explanation.

Do not store account details, personal information, private correspondence, or unrelated conversation context in the repository. Redact identifying details. Ask the user before committing their raw response transcripts. A summary of an observed failure is often sufficient.

## Triage every observed weakness

Before changing the skill, decide which layer caused the issue:

1. **Prompt/case problem:** Is the prompt ambiguous, unrealistic, leading, or missing necessary context?
2. **Host/loading problem:** Was the right skill/package loaded? Did the host expose the expected files or tools?
3. **Model variation:** Is this a one-off stochastic answer, or does the behavior recur?
4. **Skill specification gap:** Is the intended behavior absent, vague, contradictory, too hard to retrieve, or over-emphasized?
5. **Tool/runtime limitation:** Did the model lack a required source, memory, permission, or tool? A skill cannot grant capabilities the host does not provide.
6. **Scoring problem:** Was the response judged against a preference rather than the stated objective, evidence, and constraints?

Do not blame the skill for a missing host capability. Do not treat a style preference as a factual or reasoning failure.

## When to modify the repository

Modify the relevant source only when the failure is material and the diagnosis points to a correctable HONESTLY instruction or package issue.

- Update the most relevant file in .agents/skills/honestly/references/ when a principle-specific instruction needs clarification.
- Update .agents/skills/honestly/SKILL.md only when the central protocol, principle interaction, conflict resolution, or tool-selection policy is the problem.
- Update .agents/skills/honestly/examples/ to clarify a recurring distinction with a realistic illustrative example. Examples support the normative references; they do not replace them.
- Update the platform adapter or packaging process when the issue is installation, file loading, or distribution—not model behavior.
- Add a regression case when the failure reveals a reusable failure mode.

Avoid adding narrow prompt-specific rules such as "when asked about Strava, say the number is unavailable." Improve the general principle, for example "distinguish reported company metrics from third-party estimates and verify the reporting period."

## Regression and held-out tests

Keep three roles distinct:

- **Development cases:** may be inspected while improving the skill.
- **Regression cases:** known failures rerun after a change to ensure they do not return.
- **Held-out cases:** not used to write the skill or tune examples; use them to check whether the improvement generalizes.

Do not put the answer key or reviewer notes into the skill package. A ChatGPT Project test upload should include the generated HONESTLY context only, never this results process or the evaluation guide.

If a prompt has become familiar or has been copied into an example, create a fresh held-out prompt for the same behavior. Do not claim general improvement solely because the skill performs better on examples it was explicitly shown.

## Change and retest cycle

1. Save A/B outputs and score each principle separately.
2. Identify the specific recurring failure and its layer.
3. Propose the smallest relevant source change.
4. Review whether that change could create regressions in simplicity, truthfulness, context, creativity, communication, proactivity, or tool choice.
5. Update or add a regression case; keep held-out cases separate.
6. Rebuild the portable ZIP and ChatGPT Project context.
7. Run package validation and tests.
8. Repeat the affected A/B comparisons with fresh chats and the same model/settings.
9. Record positive, negative, and inconclusive results. Keep the prior version for traceability.

## Human review and repository commits

The maintainer's human review remains important, especially for creativity, critical thinking, and proactive usefulness. Do not store raw conversations in the public repository by default. Keep an anonymized report with the test ID, score, failure description, relevant excerpts only when approved, diagnosis, code/document changes, and retest outcome.

A failed test should lead to a reasoned engineering decision, not an automatic instruction patch. The goal is durable generalization, not teaching HONESTLY the expected answer to a small public test set.
