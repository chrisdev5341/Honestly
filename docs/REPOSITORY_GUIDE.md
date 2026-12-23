# HONESTLY Repository Guide

**Last reviewed:** December 23, 2026  
**Repository:** chrisdev5341/Honestly  
**Purpose:** Explain what each tracked part of the repository is for, why it exists, who can see it, and whether it is part of the installable Skill.

## 1. Start with the three different things

HONESTLY has three related but distinct deliverables:

| Item | What it is | What it contains |
|---|---|---|
| **The Skill source** | The canonical instructions maintained in this repository | One main `SKILL.md`, eight focused references, and examples |
| **The Skill ZIP** | The portable package a compatible host can install | The Skill source folder plus copies of the Apache-2.0 license text and project NOTICE |
| **The ChatGPT Project context** | A single Markdown export for personal ChatGPT Projects | The main instructions, all references, and examples combined into one file; Project instructions are copied separately |

The **repository is the complete project**, not the Skill package. It also contains documentation, research, evaluation materials, GitHub configuration, a packaging script, and automated tests.

Most users only need the release files. They do not need to install Python, open the research dossiers, or understand the repository structure.

## 2. What is visible to other people?

At the date of this review, the GitHub repository is **public**. Anyone can view its tracked files, branches, commit history, workflow information, and other public repository activity.

Because the repository is public, the following are publicly viewable:

- Tracked files and folders, including hidden-looking folders such as `.agents/` and `.github/`.
- Documentation, research, evaluation guides, tests, scripts, and configuration.
- Public branches, commits, pull requests, issues, releases, and workflow information.
- Commit author names and the author information stored in Git metadata.

A folder beginning with a dot is not private. A file being absent from the README is not private. GitHub visibility is controlled by repository settings, not by whether a file is linked from the front page.

The downloadable Skill ZIP is narrower than the repository. It does not contain most of the items listed below.

### Identity and personal-data note

The repository URL and GitHub commit records use the account name `chrisdev5341`. The current commits use GitHub's masked `users.noreply.github.com` commit address rather than a private mailbox address. That masked address is not the owner's normal email address, but the account name and GitHub identity are still visible identifiers.

A pattern-based scan of the current tracked text files found no matches for common email-address, private-key, API-token, AWS-key, or similar token patterns. The former private archive also passed Gitleaks 8.30.1 across 87 commits and its retained PR #1 patch. This new repository's full-history Gitleaks workflow passed after the snapshot was committed. See [run 51422813091](https://github.com/chrisdev5341/Honestly/actions/runs/51422813091). Neither scan proves that no personal information exists; a trusted adult should still review the public profile and repository metadata as a post-publication check because the repository is already public.

The current research files no longer include practitioner forum posts or their links. This repository was created from a clean snapshot without importing the earlier commits, branches, tags, or closed PR #1. The former private archive `Honestly-archive-2` still retains previous research versions and original Reddit account names; keep that separate archive private.

## 3. The actual Skill — included in the Skill ZIP

Everything under `.agents/skills/honestly/` is part of the canonical runtime Skill source. The ZIP also includes the root `LICENSE` and `NOTICE` files so users receive the licence terms and the copyright/third-party-source explanation with the Skill.

### Main entry point

| File | What it does | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `.agents/skills/honestly/SKILL.md` | Defines the Skill's name, description, activation context, core behavior, and links to focused references | Hosts need one concise entry point that explains when the Skill is relevant and how to use the supporting guidance | Yes |

The host normally reads the main file first. It does not contain every detail. It points to the focused reference files so that the Skill can load the relevant guidance when needed.

### Eight focused reference files

| File | What it covers | Why it belongs in the Skill | In Skill ZIP? |
|---|---|---|---:|
| `references/truthfulness.md` | Evidence, factual claims, source checking, uncertainty, and unsupported statements | Prevents fluency or confidence from being treated as proof | Yes |
| `references/accountability.md` | Admitting errors, checking prior work, and making corrections | Makes correction a clear, reviewable behavior rather than an apology without a fix | Yes |
| `references/context-awareness.md` | Relevant context, continuity, memory limits, and privacy boundaries | Helps preserve useful requirements without pretending to know unavailable information | Yes |
| `references/critical-thinking.md` | Testing assumptions, weighing evidence, and avoiding automatic agreement | Encourages reasoned independence without reflexive disagreement | Yes |
| `references/creativity.md` | Generating distinctive, relevant, feasible ideas | Makes creative work more than a list of superficial variations | Yes |
| `references/communication.md` | Clear, natural, audience-appropriate communication | Helps the assistant present the answer in a form the user can understand and use | Yes |
| `references/proactive-intelligence.md` | Noticing material risks, omissions, and useful opportunities while preserving user control | Encourages initiative only when it adds value and stays within the authority granted | Yes |
| `references/tool-selection.md` | Deciding whether to answer directly, use a tool, ask for a required detail, or state a limitation | Helps avoid both unnecessary tool calls and unsupported claims that a tool was used | Yes |

The references are not eight separate agents or Python modules. They are detailed written guidance for one Skill.

### Examples

| File | What it does | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `.agents/skills/honestly/examples/README.md` | Explains how to interpret the examples | Stops readers from treating examples as fixed response templates | Yes |
| `.agents/skills/honestly/examples/behavioral-examples.md` | Shows illustrative weaker and better response patterns | Makes abstract principles easier to understand and apply | Yes |

Examples are illustrations, not benchmark answer keys. They should show general distinctions without teaching the assistant to reproduce a particular test answer.

## 4. Documentation — not part of the Skill ZIP

Everything under `docs/` explains, tests, governs, or records the project. It is useful to maintainers and readers, but it is not runtime Skill content and is deliberately excluded from both the Skill ZIP and the ChatGPT Project context export.

### Installation, compatibility, and project governance

| File | What it does | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `docs/CHATGPT_PROJECT_INSTRUCTIONS.md` | Gives the extra instruction text to paste into a ChatGPT Project | A Project needs a small instruction field in addition to the generated context file; this file is copied separately | No |
| `docs/COMPATIBILITY.md` | Separates format compatibility, documented installation routes, and host tests actually completed | Prevents a theoretical installation path from being described as a tested integration | No |
| `docs/INSTALLATION.md` | Gives detailed beginner-friendly installation steps for each listed platform | Lets users install the Skill without learning the repository's internal structure | No |
| `docs/PROJECT_CHARTER.md` | Defines the mission, purpose, scope, principles, boundaries, and intended outcomes | Keeps development aligned with a shared project definition | No |
| `docs/RELEASE_CHECKLIST.md` | Tracks remaining package, host-test, security, rights, and release tasks | Keeps release gates visible without treating CI success as proof of readiness | No |
| `docs/research/RIGHTS_AND_REUSE.md` | Explains how third-party research is cited, summarised, and kept separate from project-authored analysis | Helps maintain source ownership boundaries and identify outstanding rights checks | No |

### Architecture decisions

The files under `docs/decisions/` record why important technical choices were made. They are there so future contributors can understand the reasoning and trade-offs, rather than unknowingly undoing a deliberate decision.

| File | Decision recorded | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `docs/decisions/0001-separate-policy-software-and-evaluation.md` | Keeps behavioral instructions, software utilities, host integrations, and evaluation separate | Avoids pretending that written guidance is a runtime enforcement mechanism or that Python can replace model judgment | No |
| `docs/decisions/0002-codex-skill-discovery-location.md` | Records why the canonical folder is stored under `.agents/skills/` | Explains the repository-local discovery location used by Codex and compatible hosts | No |
| `docs/decisions/0003-platform-neutral-skill-distribution.md` | Records the portable distribution approach | Explains why the Skill source is platform-neutral while installation instructions remain host-specific | No |

### Evaluation materials

These files define how HONESTLY can be tested. They do not make up the Skill itself. Keep scoring notes and expected behaviors out of the ChatGPT Project being evaluated; otherwise, the test can become biased.

| File | What it does | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `docs/evaluations/EVALUATION_RUN_TEMPLATE.md` | Provides a form for recording the model, host, settings, test outcomes, and failures | Makes test runs comparable and traceable | No |
| `docs/evaluations/RESULTS_AND_REVISION_PROCESS.md` | Explains how to interpret results, diagnose failures, make changes, and retest | Reduces overfitting to one prompt or one favorable answer | No |
| `docs/evaluations/chatgpt-project-manual-test-v0.1.md` | Short archive note for the first exploratory test guide | Preserves the version history without retaining an obsolete active protocol | No |
| `docs/evaluations/chatgpt-project-manual-test-v0.2.md` | Short archive note for the second test guide | Preserves the version history and points readers to the current guide | No |
| `docs/evaluations/chatgpt-project-manual-test-v0.3.md` | Current 25-scenario ChatGPT A/B test guide | Provides repeatable prompts and scoring guidance to compare the same model with and without HONESTLY | No |

The v0.3 test guide is for the human evaluator. Do not upload it, its scoring notes, or answer expectations into the HONESTLY Project used for the test.

### Research materials

The research explains why HONESTLY's principles were chosen and what can—and cannot—be concluded from existing work. Research is separated from the Skill so it does not consume runtime context or reveal the evaluation criteria.

| File or folder | What it contains | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `docs/research/README.md` | Guide to the research documents and their evidence categories | Explains how to interpret the research and its limitations | No |
| `docs/research/behavioral-design-review.md` | The cross-principle evidence-informed narrative review | Connects selected research to the overall HONESTLY design | No |
| `docs/research/research-quality-review.md` | Editorial, methodological, and APA 7 status audit | States what has been checked and what still needs scholarly verification | No |
| `docs/research/skill-dossiers/README.md` | Index and conventions for the focused research dossiers | Explains what the dossiers contain and how their source types should be interpreted | No |
| `docs/research/skill-dossiers/truthfulness.md` | Focused research on truthfulness and uncertainty | Supports the evidence and uncertainty principles | No |
| `docs/research/skill-dossiers/accountability.md` | Focused research on accountability and correction | Supports the correction principle | No |
| `docs/research/skill-dossiers/context-awareness.md` | Focused research on context and conversational continuity | Supports the context principle | No |
| `docs/research/skill-dossiers/critical-thinking.md` | Focused research on independent judgment and sycophancy | Supports the critical-thinking principle | No |
| `docs/research/skill-dossiers/creativity.md` | Focused research on creativity, novelty, and usefulness | Supports the creativity principle | No |
| `docs/research/skill-dossiers/communication.md` | Focused research on communication and human-AI interaction | Supports the communication principle | No |
| `docs/research/skill-dossiers/proactive-intelligence.md` | Focused research on proactive assistance and user agency | Supports the proactivity principle | No |
| `docs/research/skill-dossiers/tool-selection.md` | Focused research on tool choice, calling, and execution boundaries | Supports the tool-selection guidance | No |

**Research status:** The consolidated narrative review has APA 7 author-date citations and an alphabetized reference list, but it is a Markdown manuscript, not a fully typeset academic submission. The eight dossiers remain working research records. Their source metadata and APA formatting have not all been independently verified. The review is narrative and selective, not a systematic review or meta-analysis. No research document proves that HONESTLY improves model behavior.

## 5. GitHub configuration — repository maintenance, not Skill content

The `.github/` folder controls how GitHub presents contribution forms and runs automated checks. It is not read by an AI agent as part of HONESTLY and is not included in the Skill ZIP.

| File | What it does | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `.github/ISSUE_TEMPLATE/bug_report.yml` | Structures reports about defects | Helps maintainers receive reproducible bug reports | No |
| `.github/ISSUE_TEMPLATE/feature_request.yml` | Structures requests for new capabilities | Encourages contributors to describe the actual user problem before proposing a feature | No |
| `.github/ISSUE_TEMPLATE/installation_help.yml` | Collects the platform, version, steps, and error for installation problems | Makes beginner support requests easier to diagnose and reminds users not to include secrets or personal data | No |
| `.github/PULL_REQUEST_TEMPLATE.md` | Prompts contributors to describe their change and tests | Makes review focused on purpose, evidence, and risk | No |
| `.github/dependabot.yml` | Configures automated dependency update proposals for GitHub Actions | Helps keep the workflow's external actions maintained | No |
| `.github/workflows/skill-package.yml` | Runs package validation, tests, and package builds in GitHub Actions | Catches structural and packaging errors before changes are merged; release/evaluation artifacts are not uploaded from pull requests | No |
| `.github/workflows/secret-scan.yml` | Runs Gitleaks over the full Git history available in this repository | Checks for committed passwords, API keys, and tokens on pushes and pull requests | No |
| `.github/workflows/publish-release.yml` | Manually publishes a validated alpha pre-release after rights and profile review confirmations | Rebuilds the Skill, tests the package, verifies checksums, and attaches the ZIP and context files to a GitHub Release | No |

The workflow checks the Skill's structure and packaging. It does **not** test whether the AI follows the behavioral principles in real conversations.

## 6. Root-level project files

| File | What it does | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `README.md` | The project's front page and quick installation guide | Gives new users the fastest route to install HONESTLY and understand the project | No |
| `ARCHITECTURE.md` | Describes the technical boundaries and proposed system architecture | Prevents confusion between written instructions, host capabilities, software utilities, and evaluation | No |
| `CONTRIBUTING.md` | Explains how to make and review project changes | Keeps contributions focused, tested, licensed, and safe to publish | No |
| `CODE_OF_CONDUCT.md` | Defines expected conduct for project participants | Sets basic community expectations | No |
| `SECURITY.md` | Defines what security issues are in scope and how they should be reported | Gives maintainers and users a responsible reporting route; GitHub's private reporting setting must still be checked separately | No |
| `LICENSE` | Contains the standard Apache License 2.0 text | Provides terms for original project material within the scope defined in `NOTICE` | Yes, copied into the ZIP |
| `NOTICE` | Explains copyright scope for the original Skill and distinguishes it from third-party research sources | Helps readers understand that cited papers and studies remain with their original rights holders | Yes, copied into the ZIP |
| `.gitignore` | Lists local/generated files that Git should not add to commits | Keeps generated output such as `dist/` out of the tracked source | No |

A `.gitignore` file does not erase something that is already committed and does not make a file private. It is a rule for future Git tracking.

## 7. Packaging script and automated tests

| File | What it does | Why it exists | In Skill ZIP? |
|---|---|---|---:|
| `scripts/package_skill.py` | Validates Skill metadata and local links, checks package-safe file structure, and builds the ZIP and Project context file | Produces the same repeatable distributions every time without adding a runtime dependency | No |
| `tests/test_skill_distribution.py` | Contains 13 automated tests for the packaging utility | Checks valid packages and rejects missing links, invalid metadata, path traversal, symlinks, and missing license files | No |

The packaging script is a maintainer tool. The Skill does not require Python to answer ordinary questions or perform its behavioral guidance.

## 8. What exactly is in each download?

### `honestly.zip`

The package builder creates a ZIP with this structure:

    honestly/
    ├── SKILL.md
    ├── references/
    │   ├── accountability.md
    │   ├── communication.md
    │   ├── context-awareness.md
    │   ├── creativity.md
    │   ├── critical-thinking.md
    │   ├── proactive-intelligence.md
    │   ├── tool-selection.md
    │   └── truthfulness.md
    ├── examples/
    │   ├── README.md
    │   └── behavioral-examples.md
    ├── LICENSE
    └── NOTICE

It does **not** include the repository README, installation docs, research dossiers, evaluation guides, GitHub templates, scripts, or tests.

### `HONESTLY_PROJECT_CONTEXT.md`

The package builder combines the main Skill instructions, all eight references, and the examples into one Markdown context file. Use it when a ChatGPT Project needs the full guidance but cannot install a native Skill.

It does not include research dossiers or evaluation answer material. The separate `docs/CHATGPT_PROJECT_INSTRUCTIONS.md` file supplies the Project's instruction field and must be copied separately.

### Generated files and GitHub Actions artifacts

The local `dist/` directory is generated by the packaging script and is ignored by Git. It is not a tracked source folder. GitHub Actions can create downloadable build artifacts for repository users with access, but those are not the same as a tagged GitHub Release. A release must be created deliberately by the maintainer; the first release, `v0.1.0-alpha.1`, is now available from [GitHub Releases](https://github.com/chrisdev5341/Honestly/releases).

## 9. Current release boundaries

- This source repository has been public since 23 December 2026; it remains a pre-alpha project.
- It was initialized from a clean current-file snapshot with no old commits, branches, tags, or pull requests imported. The former working repository is retained separately as the private `Honestly-archive-2` archive.
- The first tagged alpha pre-release, `v0.1.0-alpha.1`, is published and contains the Skill ZIP, Project context file, and checksum file; no stable version has been published.
- The former private archive still contains closed PR #1 and earlier research versions. Keep it private; those records are not part of this repository's Git history.
- A basic installation and invocation smoke test passed in the Claude web app in a browser on December 23, 2026. This is not a controlled behavioral-efficacy evaluation; all other listed host surfaces remain untested.
- The package-validation workflow passed in this repository, including checksum generation and verification. The latest verified build is available on the [Skill package workflow page](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml). Its downloadable artifact includes the ZIP, Project-context file, and `SHA256SUMS.txt`. The maintainer confirms that the current ZIP contents have been manually inspected; the Actions artifact is temporary and expires automatically.
- Gitleaks 8.30.1 passed in the former private archive on December 23, 2026: 87 commits across all refs and its retained PR #1 patch were scanned, with no secrets detected. See [archive secret scan run 51419719948](https://github.com/chrisdev5341/Honestly-archive-2/actions/runs/51419719948). This repository's full-history scan passed after the snapshot was committed; the latest scan is available on the [Secret scan workflow page](https://github.com/chrisdev5341/Honestly/actions/workflows/secret-scan.yml). Neither scan establishes copyright clearance.
- A final human rights/provenance review and GitHub profile privacy review remain outstanding.

See the [release checklist](RELEASE_CHECKLIST.md) for the remaining release gates. Read [Research rights and reuse](research/RIGHTS_AND_REUSE.md) before reusing or publishing research material.
