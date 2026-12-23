# Research at HONESTLY

This directory contains the evidence base and design rationale for HONESTLY. It is intended for maintainers, reviewers, and readers who want to inspect why a behavioral principle was included and what its limitations are.

## Start here

- [Behavioral design review](behavioral-design-review.md) — the cross-principle evidence-informed narrative review.
- [Focused research dossiers](skill-dossiers/README.md) — detailed source notes for each behavioral principle and for tool selection.
- [Research quality review](research-quality-review.md) — editorial audit, citation limitations, and the work required before describing this material as a formal systematic review or peer-reviewed paper.

## How to read these documents

The research material is not part of the installable HONESTLY Skill. It is kept in the repository so readers can inspect the rationale, challenge the interpretation, and suggest corrections. The package builder deliberately excludes this directory from the Skill ZIP and ChatGPT Project context export.

The dossiers are **maintainer research records**, not eight independent peer-reviewed papers. They contain a mix of:

1. Peer-reviewed journal and conference papers.
2. Preprints, which have not necessarily completed peer review.
3. Official technical documentation and standards.
4. Open-source software and benchmark repositories.
5. Software and benchmark resources, used to identify implementation patterns rather than prove effectiveness.

These source types do not have equal evidential weight. A software repository demonstrates that an implementation exists; it does not demonstrate that the implementation is effective. A preprint is provisional. A self-selected forum discussion is not a representative sample of users.

**Source-use note:** Third-party practitioner posts have been removed from the current research text. Bibliographic metadata and source links are retained for traceability; full articles, abstracts, figures, tables, code, and dataset contents are not intentionally reproduced. See [Research rights and reuse](RIGHTS_AND_REUSE.md).

## Research approach and limits

The cross-principle review is an **evidence-informed narrative review**, not a systematic review or meta-analysis. The source selection is focused and selective. It prioritizes original studies, peer-reviewed proceedings, journal articles, official specifications, and primary project repositories. It does not claim exhaustive coverage of every database or publication.

The research informs design hypotheses and evaluation questions. It does not establish that HONESTLY improves model performance, reduces hallucinations, or works identically across hosts. Those claims require controlled behavioral tests.

## Citation style

The cross-principle review uses APA 7 author-date citations and an alphabetized reference list. The dossiers aim to use APA 7 for scholarly references. Software repositories are listed as implementation references, not as empirical evidence or as a claim that the projects' documentation is being relicensed.

Before a formal academic submission, verify every author list, publication status, venue, volume/issue, page range, article number, DOI, and in-text citation against the publisher or original source. Apply hanging indents in the final rendered document. Markdown itself does not reliably display APA hanging indents.

## Updating the research

Before adding third-party material, follow the [Research rights and reuse policy](RIGHTS_AND_REUSE.md).

Before adding third-party material, follow the [Research rights and reuse policy](RIGHTS_AND_REUSE.md).
When adding or changing a source:

- Prefer the original paper or official publisher record over secondary summaries.
- Record whether it is peer reviewed, a preprint, documentation, software, or practitioner commentary.
- Use a DOI link where one exists; otherwise use a stable publisher or repository URL.
- Cite the source where its finding is discussed.
- State the population, task, and boundary conditions when they affect interpretation.
- Do not turn correlation into causation or a benchmark result into a universal claim.
- Record the review date for sources and platform documentation that can change.
- Keep findings, interpretation, and HONESTLY design decisions distinct.
