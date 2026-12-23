# Research quality review

**Review date:** December 22, 2026  
**Scope:** Cross-principle review and eight supporting research dossiers  
**Purpose:** Editorial and methodological assessment for the publicly available repository and subsequent versioned releases  
**Status:** Revised narrative review; dossier-level bibliographic and source-use verification remains in progress

## Executive assessment

The research has a useful structure and a defensible central purpose: it separates evidence from HONESTLY's design choices and avoids claiming that the Skill has already improved model behavior. The current research wording is more suitable for public review. This repository was created from a clean snapshot without importing the earlier Git history or closed PR #1. The former private archive, `Honestly-archive-2`, still retains earlier research versions and must remain private if those materials are to remain inaccessible.

It is **not yet a fully audited academic publication**. The cross-principle review has been restructured as an evidence-informed narrative review with APA 7 author-date citations and one alphabetized reference list. The eight dossiers remain working research records. Their bibliographies are not yet uniformly formatted as single APA 7 reference lists, and not every citation and bibliographic field has been independently checked against its original publication record.

Do not describe the overall research as a systematic review, meta-analysis, or peer-reviewed paper.

## 1. What was improved

- Reorganized the cross-principle document into a conventional narrative-review structure: abstract, keywords, introduction, method, evidence synthesis, design implications, evaluation requirements, limitations, conclusion, and references.
- Added an explicit statement that the review is selective and narrative, not systematic.
- Added transparent limitations: no registered protocol, exhaustive database search log, screening counts, formal risk-of-bias assessment, or quantitative synthesis.
- Replaced numbered source references in the synthesis with APA-style author-date citations.
- Consolidated the paper's cited scholarly sources into one alphabetized reference list.
- Separated research findings from HONESTLY design implications.
- Made clear that the manual evaluation cases are test materials, not completed experimental results.
- Added this research directory guide and clarified that the dossiers are maintainer research records rather than independent academic papers.
- Kept research and evaluation answer material outside the installable Skill.

## 2. Evidence and methodology assessment

### Strengths

- The dossiers cover the seven stated behavioral principles and tool selection.
- The evidence base includes peer-reviewed work, benchmark papers, preprints, official documentation, and implementation repositories. Practitioner forum material has been removed from the current public-facing dossiers.
- Source types are generally distinguished rather than treated as equivalent.
- The documents discuss failure modes, trade-offs, boundary conditions, and limitations.
- The design synthesis does not claim that a prompt can guarantee honesty, calibration, memory, or safe tool execution.
- The framework includes evaluation questions rather than treating plausible-sounding instructions as proof of effectiveness.

### Limitations

- The research process was not recorded as a reproducible systematic search. Search strings, databases searched, date ranges, duplicate removal, screening counts, and exclusion reasons are incomplete.
- No formal risk-of-bias or evidence-certainty assessment was completed.
- The evidence is uneven across principles. Truthfulness, correction, and tool selection have comparatively direct benchmark literature; communication and proactivity draw on more heterogeneous tasks and contexts.
- Several recent sources are preprints or newly published work. Their publication status and metadata can change.
- The current public-facing review does not use social-media anecdotes as evidence.
- No quantitative synthesis or meta-analysis was attempted.
- No controlled experiment has evaluated HONESTLY itself.

These are not merely formatting issues. A professional research paper must disclose them rather than imply a stronger method than was used.

## 3. APA 7 assessment

### Cross-principle review

The revised cross-principle review now uses:

- Author-date in-text citations.
- An alphabetized reference list.
- Sentence case for article and report titles.
- Italics for journal titles, volume numbers, and standalone works where appropriate.
- DOI links in URL form where available.
- Clear labels for preprints.

This is an APA 7-oriented Markdown manuscript, not a fully typeset APA manuscript. Markdown does not reliably create APA hanging indents, title-page layout, page headers, or other word-processor formatting. Apply those details if the paper is later submitted to a journal, conference, school, or other formal venue.

### Supporting dossiers

The dossier references need a separate harmonization pass. Current issues include:

- Some dossiers divide scholarly papers and software repositories into separate lists. Software resources are implementation references, not scholarly papers.
- The critical-thinking dossier separates scholarly references and supplementary source inventories by source type.
- Reference metadata and formatting vary between dossiers, particularly conference proceedings, software records, online forum posts, and preprints.
- Reddit and other practitioner-post examples and links have been removed from the current research files. Earlier versions and the historical PR #1 diff remain in the separate private `Honestly-archive-2` archive, not in this repository's clean Git history.
- Some author initials and conference-proceedings formats require publisher-record verification.
- In-text citation-to-reference matching has not been exhaustively audited across all eight files.
- DOI and URL resolution has not been exhaustively tested for every listed source.

The dossiers should remain identified as working evidence records until this pass is complete. Do not claim that every reference in every dossier is fully APA 7 compliant.

## 4. Source spot-checks completed

The following primary records were checked during this editing pass:

- Min et al.'s FActScore record: ACL Anthology confirms the author list, 2023 EMNLP proceedings, pages 12076–12100, and DOI 10.18653/v1/2023.emnlp-main.741.
- Ross et al.'s When2Call record: ACL Anthology confirms the author list, NAACL 2025 proceedings, pages 3391–3409, and DOI 10.18653/v1/2025.naacl-long.174.
- Doshi and Hauser's creativity study: PubMed and the publisher record confirm the 2024 *Science Advances* article, volume 10, issue 28, article eadn5290, and DOI 10.1126/sciadv.adn5290.
- Bérubé et al.'s proactive voice-assistant review: the publisher record confirms the 2024 review article in *Computers in Human Behavior Reports*, volume 14, article 100411, DOI 10.1016/j.chbr.2024.100411.

These are spot-checks, not a full reference audit. They do not certify every entry in the eight dossiers or every citation in the consolidated review.

## 5. Required work before formal academic submission

1. Build a source inventory containing every citation in all eight dossiers.
2. Verify each record against the publisher, proceedings, DOI landing page, or original repository.
3. Record publication status: peer-reviewed article, conference paper, preprint, official documentation, software, or dataset.
4. Check for retractions, corrections, duplicate preprint/publication records, and superseded versions.
5. Check every in-text citation against the reference list and every reference against an in-text citation or a clearly labeled supplementary-source list.
6. Apply APA 7 consistently across the dossiers. Use one alphabetized reference list per dossier, or label non-cited software inventories separately as resources inspected.
7. Correct author names and initials, publication titles, journal/volume/issue details, page ranges, article numbers, publisher names, dates, and DOI links.
8. Add a reproducible search log if the project intends to claim a systematic or scoping review. Otherwise retain the narrative-review label.
9. Ask a knowledgeable human reviewer to inspect the manuscript and a sample of each dossier's references.
10. If preparing a formal submission, export the manuscript to a format that supports APA hanging indents and title-page formatting, then proofread the rendered document.

## 6. Recommended public description

Use wording such as:

> HONESTLY includes an evidence-informed narrative review and eight supporting research dossiers. The research discusses selected peer-reviewed studies, preprints, technical documentation, and software resources. It informs the framework's design but does not establish that HONESTLY improves model behavior. The review is selective rather than systematic, and dossier-level reference verification and source-use review remain ongoing.

Avoid wording such as "scientifically proven," "systematic review," "meta-analysis," "peer-reviewed framework," or "validated to reduce hallucinations."

## 7. Source records checked in this pass

- [FActScore — ACL Anthology](https://aclanthology.org/2023.emnlp-main.741/)
- [When2Call — ACL Anthology](https://aclanthology.org/2025.naacl-long.174/)
- [Generative AI and creativity — PubMed](https://pubmed.ncbi.nlm.nih.gov/38996021/)
- [Proactive behavior in voice assistants — publisher record](https://www.sciencedirect.com/science/article/pii/S2451958824000447)
- [APA Style — Reference examples](https://apastyle.apa.org/style-grammar-guidelines/references/examples)


## 8. Copyright and source-use review

The current research revision removes practitioner forum examples and replaces extended descriptions of software project documentation with short source identifiers and links. The research is intended to retain bibliographic facts, brief summaries in independent wording, and project-authored interpretation; it does not intentionally reproduce article abstracts or full text, publisher figures or tables, source code, or dataset contents.

This is an editorial risk-reduction step, not a legal clearance. No complete source-by-source comparison against every publisher full text, repository licence, dataset licence, or potential close paraphrase has been completed. Every reference still needs its title, authors, publication status, venue, DOI/URL, and claim support checked against the primary source. Any third-party quotation, image, table, code, or dataset content must be removed unless its use is clearly permitted or separately licensed.

The earlier private archive's history is a separate issue: its commits and closed PR #1 retain prior research versions and forum-source links. This repository was initialized from a clean snapshot without importing those records. Keep the archive private. See [Research rights and reuse](RIGHTS_AND_REUSE.md) and the [release checklist](../RELEASE_CHECKLIST.md).


