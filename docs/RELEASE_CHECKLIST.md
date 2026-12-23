# Public repository and first versioned release checklist

**Current status:** HONESTLY is a publicly available pre-alpha project. The source repository and first downloadable alpha pre-release (`v0.1.0-alpha.1`) were published on 23 December 2026. No stable version has been published. This repository is a clean snapshot of the reviewed current files. It was initialized with a new Git history and no old commits, branches, tags, or pull requests were imported. The former working repository is retained separately as the private `Honestly-archive-2` archive; keep that archive private because it contains earlier research versions and closed PR #1. This repository is a clean snapshot of the reviewed current files. It was initialized with a new Git history and no old commits, branches, tags, or pull requests were imported. The former working repository is retained separately as the private `Honestly-archive-2` archive; keep that archive private because it contains earlier research versions and closed PR #1.

The initial alpha release workflow completed successfully and required confirmation of a trusted-adult review of the distributable package and the public profile. Those confirmations are release-workflow attestations, not independent legal advice or a guarantee of non-infringement. The broader source-by-source rights and provenance review of the research materials is still incomplete and should be completed before subsequent releases.

## Phase 1 — Repository and content preparation

- [x] Keep the canonical Skill under `.agents/skills/honestly/`.
- [x] Keep research and evaluation material outside the runtime Skill package and Project context export.
- [x] Add `NOTICE` to distinguish original project-authored material from third-party research and other cited sources.
- [x] Correct the identified Bérubé et al. journal volume and author metadata in the research synthesis.
- [x] Remove Reddit and other practitioner-post examples and links from the current research files; retain concise bibliographic references and project analysis.
- [x] Create this repository from the cleaned current-file snapshot without importing old Git history, branches, tags, or pull requests.
- [x] Retain the former repository separately as `Honestly-archive-2`; keep it private because its history and closed PR #1 contain earlier research material.
- [x] Run Gitleaks 8.30.1 against the former private archive: 87 commits across all refs and its retained PR #1 patch were scanned, with no leaks reported. See [archive secret-scan run 51419719948](https://github.com/chrisdev5341/Honestly-archive-2/actions/runs/51419719948). This is not a scan of this new repository.
- [x] Confirm that this repository's own full-history Gitleaks workflow passes after the clean snapshot was committed. [Latest full-history scan, run 51428361473](https://github.com/chrisdev5341/Honestly/actions/runs/51428361473) completed successfully with no leaks reported.
- [x] Record that the pre-release workflow required and received confirmation of a trusted-adult review of authorship, AI-assisted drafting, and third-party material in the distributable package. This is an attestation, not a legal clearance. See `docs/research/RIGHTS_AND_REUSE.md` and `NOTICE`.
- [ ] Complete a separate source-by-source rights and provenance review of the wider research documentation before subsequent releases.
- [x] Record that the pre-release workflow required and received confirmation of a trusted-adult review of the public profile and repository metadata.
- [x] Confirm that the old archive remains private and is separate from the public source repository.
- [x] Add a manual GitHub Actions pre-release workflow that rebuilds and tests the distribution, generates and verifies checksums, and creates a GitHub pre-release only after both publication-review confirmations are supplied.

## Phase 2 — Distribution and host checks

The same current-file snapshot passed package validation and the distribution tests in the former private archive. Its successful source build is recorded in [run 51419719898](https://github.com/chrisdev5341/Honestly-archive-2/actions/runs/51419719898). The validation workflow on this repository passed and produced the current downloadable artifact. The stale checksum file was deliberately not copied. The workflow generates and verifies a fresh `SHA256SUMS.txt` from the exact ZIP and Project-context files in each main-branch build artifact. The latest build passed on the current reviewed file snapshot: [run 51428361472](https://github.com/chrisdev5341/Honestly/actions/runs/51428361472). Its artifact contains the Skill ZIP, Project context, and verified checksum file.

- [x] Run `python scripts/package_skill.py --check-only` for the source snapshot.
- [x] Run `python -m unittest discover -s tests -p 'test_skill_distribution.py' -v` for the source snapshot.
- [x] Build `honestly.zip` and `HONESTLY_PROJECT_CONTEXT.md` for the source snapshot.
- [x] Manually inspect the source snapshot's ZIP. It contains only `honestly/SKILL.md`, the runtime `references/` and `examples/`, `honestly/LICENSE`, and `honestly/NOTICE`; no research dossiers or evaluation answer material are included.
- [x] Test one real host installation and invocation path: Claude web app in a browser, 23 December 2026. The maintainer reports that installation and use worked. Model and browser/OS versions were not recorded.
- [x] Record the successful Claude browser smoke test in `docs/COMPATIBILITY.md`. Other Claude surfaces and hosts remain "Not tested".
- [x] Run the package-validation workflow in this new repository and confirm that all checks pass. [Run 51428361472](https://github.com/chrisdev5341/Honestly/actions/runs/51428361472) completed successfully.
- [x] Download and inspect the new repository's build artifact; the maintainer confirms that the current ZIP contents were checked.
- [x] Generate and verify fresh SHA-256 checksums for the exact new `honestly.zip` and `HONESTLY_PROJECT_CONTEXT.md` files. The checksum step passed in [run 51428361472](https://github.com/chrisdev5341/Honestly/actions/runs/51428361472); the checksum file is included in that run's downloadable artifact.

## Phase 3 — Public repository follow-up and first versioned release

- [ ] Complete an independent source-by-source rights/provenance review of all research references before the next release. The initial workflow's rights-review confirmation covered the distributable package and is not a full research audit.
- [x] Confirm that the latest completed secret scan passed with no findings reported; see the [Secret scan workflow](https://github.com/chrisdev5341/Honestly/actions/workflows/secret-scan.yml).
- [ ] Confirm the GitHub security-reporting route and the available security settings.
- [ ] Confirm branch protection for `main`, including required validation checks where supported.
- [x] Record that the release workflow required and received confirmation of a trusted-adult review of the public profile and release information.
- [x] Confirm that this clean repository is public (23 December 2026).
- [x] Publish `v0.1.0-alpha.1` using the [Publish HONESTLY pre-release workflow](https://github.com/chrisdev5341/Honestly/actions/runs/51429175131). The workflow rebuilt and tested the distribution, generated and verified checksums, and created the GitHub pre-release.
- [x] Attach `honestly.zip`, `HONESTLY_PROJECT_CONTEXT.md`, and matching `SHA256SUMS.txt` to the release. All three assets are uploaded.
- [x] State in the release notes that behavioral efficacy has not yet been established and identify the Claude web-app smoke test as the only tested host surface.

## Status and claims

This repository contains a clean file snapshot, not a history rewrite of the former archive. The source repository and `v0.1.0-alpha.1` release are public; the old `Honestly-archive-2` repository and its historical PR #1 remain private if the goal is to keep earlier research versions inaccessible. The clean history and alpha publication do not themselves establish full copyright clearance.

HONESTLY is an experimental, pre-alpha Agent Skill. Its research is a selective, evidence-informed narrative review, not a systematic review or meta-analysis. The research informs the Skill's design but does not establish that the Skill improves model behavior. A successful package build or installation is not evidence of behavioral efficacy.
