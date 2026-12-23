# First release checklist

**Current status:** HONESTLY is a private pre-alpha release candidate. This repository is a clean snapshot of the reviewed current files. It was initialized with a new Git history and no old commits, branches, tags, or pull requests were imported. The former working repository is retained separately as the private `Honestly-archive-2` archive; keep that archive private because it contains earlier research versions and closed PR #1.

The current research files have been revised to remove third-party forum posts and replace extended software-documentation descriptions with concise source identifiers and links. Source-by-source rights and provenance review is still incomplete. No public release has been published.

## Phase 1 — Repository and content preparation

- [x] Keep the canonical Skill under `.agents/skills/honestly/`.
- [x] Keep research and evaluation material outside the runtime Skill package and Project context export.
- [x] Add `NOTICE` to distinguish original project-authored material from third-party research and other cited sources.
- [x] Correct the identified Bérubé et al. journal volume and author metadata in the research synthesis.
- [x] Remove Reddit and other practitioner-post examples and links from the current research files; retain concise bibliographic references and project analysis.
- [x] Create this repository from the cleaned current-file snapshot without importing old Git history, branches, tags, or pull requests.
- [x] Retain the former repository separately as `Honestly-archive-2`; keep it private because its history and closed PR #1 contain earlier research material.
- [x] Run Gitleaks 8.30.1 against the former private archive: 87 commits across all refs and its retained PR #1 patch were scanned, with no leaks reported. See [archive secret-scan run 51419719948](https://github.com/chrisdev5341/Honestly-archive-2/actions/runs/51419719948). This is not a scan of this new repository.
- [x] Confirm that this repository's own full-history Gitleaks workflow passes after the clean snapshot was committed. [Run 51422813091](https://github.com/chrisdev5341/Honestly/actions/runs/51422813091) completed successfully with no leaks reported.
- [ ] Have the project maintainer and a trusted adult reviewer check the Skill's human-authored contribution, any AI-assisted drafting, and every third-party element against its source licence or applicable legal basis. See `docs/research/RIGHTS_AND_REUSE.md` and `NOTICE`.
- [ ] Review the owner's public GitHub profile and all user-visible repository metadata for personal information.
- [ ] Confirm that the old archive remains private and is not linked as the public release repository.

## Phase 2 — Distribution and host checks

The same current-file snapshot passed package validation and the distribution tests in the former private archive. Its successful source build is recorded in [run 51419719898](https://github.com/chrisdev5341/Honestly-archive-2/actions/runs/51419719898). The validation workflow on this repository passed for the initial clean snapshot and produced a downloadable artifact. The stale checksum file was deliberately not copied. The workflow now generates and verifies a fresh `SHA256SUMS.txt` from the exact ZIP and Project-context files in each main-branch build artifact; verify this step on the latest run.

- [x] Run `python scripts/package_skill.py --check-only` for the source snapshot.
- [x] Run `python -m unittest discover -s tests -p 'test_skill_distribution.py' -v` for the source snapshot.
- [x] Build `honestly.zip` and `HONESTLY_PROJECT_CONTEXT.md` for the source snapshot.
- [x] Manually inspect the source snapshot's ZIP. It contains only `honestly/SKILL.md`, the runtime `references/` and `examples/`, `honestly/LICENSE`, and `honestly/NOTICE`; no research dossiers or evaluation answer material are included.
- [x] Test one real host installation and invocation path: Claude web app in a browser, 23 December 2026. The maintainer reports that installation and use worked. Model and browser/OS versions were not recorded.
- [x] Record the successful Claude browser smoke test in `docs/COMPATIBILITY.md`. Other Claude surfaces and hosts remain "Not tested".
- [x] Run the package-validation workflow in this new repository and confirm that all checks pass. [Run 51422813020](https://github.com/chrisdev5341/Honestly/actions/runs/51422813020) completed successfully.
- [ ] Download and inspect the new repository's build artifact.
- [x] Generate and verify fresh SHA-256 checksums for the exact new `honestly.zip` and `HONESTLY_PROJECT_CONTEXT.md` files. The checksum step passed in [run 51423180325](https://github.com/chrisdev5341/Honestly/actions/runs/51423180325); the checksum file is included in that run's downloadable artifact.

## Phase 3 — Public release (not started)

- [ ] Complete an independent human rights/provenance review against the exact release files and all referenced sources.
- [ ] Confirm that this repository's secret scan has no unresolved findings.
- [ ] Confirm the GitHub security-reporting route and the available security settings.
- [ ] Confirm branch protection for `main`, including required validation checks where supported.
- [ ] Review the final README, release metadata, and public GitHub profile with a trusted adult.
- [ ] Only after those checks are complete, make this clean repository public.
- [ ] Create the first pre-release from the reviewed `main` commit (suggested tag: `v0.1.0-alpha.1`).
- [ ] Attach the newly built `honestly.zip`, `HONESTLY_PROJECT_CONTEXT.md`, and matching `SHA256SUMS.txt`.
- [ ] State clearly in the release notes that behavioral efficacy has not yet been established and list only host surfaces that were actually tested.

## Status and claims

This repository contains a clean file snapshot, not a history rewrite of the former archive. The old `Honestly-archive-2` repository and its historical PR #1 must remain private if the goal is to keep earlier research versions inaccessible. The clean history does not itself establish copyright clearance.

HONESTLY is an experimental, pre-alpha Agent Skill. Its research is a selective, evidence-informed narrative review, not a systematic review or meta-analysis. The research informs the Skill's design but does not establish that the Skill improves model behavior. A successful package build or installation is not evidence of behavioral efficacy.
