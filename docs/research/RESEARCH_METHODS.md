# Research Methods and Evidence Standards

**Project:** HONESTLY — The Intelligence Integrity Framework  
**Review status:** Retrospective documentation of the current research collection  
**Last reviewed:** 2026-12-22  
**Review type:** Targeted narrative evidence review with focused topic dossiers

## Abstract

This document explains how the HONESTLY research collection should be interpreted, cited, updated, and evaluated. The collection brings together peer-reviewed studies, conference papers, preprints, official technical documentation, and software repositories. These source types do not provide equivalent evidence. Peer-reviewed studies and systematic reviews inform empirical claims; preprints are provisional; official documentation describes product behavior; and source repositories show implementation choices. Social-media posts and individual forum anecdotes have been removed from the current public-facing dossiers. The existing dossiers preserve research dates, topic scopes, and references, but they do not preserve a complete database-by-database search log, a preregistered protocol, duplicate-removal records, or screening counts. The collection is therefore described as a targeted narrative evidence review, not a systematic review or meta-analysis. This distinction is intentional and should remain explicit until a reproducible systematic search is actually conducted.

**Keywords:** evidence review, research methods, APA 7, source appraisal, large language models, behavioral skills, reproducibility

## 1. Purpose and scope

The research collection supports design decisions for the HONESTLY behavioral Skill. It examines evidence relevant to eight connected areas:

1. truthfulness and uncertainty;
2. accountability and correction;
3. context awareness and continuity;
4. critical thinking and resistance to sycophancy;
5. creativity and originality;
6. communication;
7. proactive intelligence; and
8. tool selection and execution.

The research is used to identify plausible design principles, failure modes, evaluation questions, and limitations. It is not evidence that HONESTLY itself improves model behavior. That claim would require controlled evaluation of the Skill against a baseline using the same model, host, tools, settings, and task conditions.

## 2. Review type and methodological limits

The existing collection is a **targeted narrative evidence review**. It is not a systematic review, scoping review conducted under a registered protocol, or meta-analysis.

The dossiers retain topic scopes, research dates, explanatory synthesis, limitations, and source references. However, the original research work did not preserve all information required to reproduce a systematic search and selection process. In particular, the repository does not contain a complete record of:

- exact search strings for every source database or platform;
- database-by-database search dates and result counts;
- duplicate identification and removal;
- title, abstract, and full-text screening counts;
- a preregistered eligibility protocol;
- independent reviewer decisions or adjudication records; or
- a formal risk-of-bias assessment for every included study.

The absence of these records means that the research collection cannot claim exhaustive coverage, systematic screening, or PRISMA 2020 compliance. PRISMA 2020 is a reporting guideline for systematic reviews and expects transparent reporting of eligibility criteria, information sources, search strategies, and study selection (Page et al., 2021). HONESTLY should not use the term *systematic review* unless a future project actually performs and documents that process.

This limitation does not make the existing research unusable. It defines what readers can reasonably infer from it: the dossiers are structured, topic-focused evidence reviews intended to inform design and future testing, not exhaustive maps of the literature.

## 3. Source types and evidence hierarchy

The research collection uses several source types. They must be identified and interpreted separately. The current public-facing dossiers do not use social-media posts or individual forum anecdotes as evidence; those exploratory examples have been removed from the current text.

| Source type | Appropriate use | What it does not establish |
|---|---|---|
| Peer-reviewed journal articles and conference papers | Empirical findings, validated methods, benchmarks, systematic reviews, and established limitations within the study's scope. | Universal behavior across all models, products, populations, or tasks. |
| Preprints and working papers | Emerging findings, methods, hypotheses, and evidence that may not yet have completed peer review. | Settled consensus or independently validated conclusions. |
| Official technical documentation | Current installation paths, product capabilities, API behavior, and documented constraints. | Behavioral effectiveness or independent verification of product claims. |
| Open-source repositories and software | Concrete implementation patterns, schemas, tests, and reproducible artifacts. | Evidence that the implementation is effective, secure, or suitable for all contexts. |

When sources disagree, the dossier should describe the disagreement and compare publication status, model/version, sample, method, evaluation conditions, and outcome measure. Do not select the most favorable result without explaining why it is more applicable.

A benchmark score is valid only for the benchmark version, model, tools, task set, and evaluation method used. Results from older models or an earlier benchmark release must not be presented as evidence of current product performance.

## 4. Source appraisal

Before using a source to support a substantive claim, reviewers should record or consider:

- **Identity:** Are the author, title, publication venue, date, and source URL or DOI identifiable?
- **Publication status:** Is the work peer-reviewed, a preprint, official documentation, source code, or a dataset?
- **Question and scope:** What question did the source actually study, and which populations, models, tasks, and settings were included?
- **Method:** What data, sample, experimental design, benchmark, comparison, and measures were used?
- **Results:** What did the authors report, and are the effect sizes or claims being represented accurately?
- **Limitations:** What do the authors identify as limitations? What additional limitations follow from the study design?
- **Applicability:** How closely does the evidence match the HONESTLY use case?
- **Independence:** Is the source independent of the product or system being evaluated?
- **Reproducibility:** Are the paper, data, code, benchmark version, or materials available for inspection?

Do not infer causation from a correlation, generalize a narrow experiment to all assistants, or convert an observed user preference into an objective quality standard. If source metadata or findings cannot be verified, state the uncertainty and avoid relying on the source for a central claim.

## 5. APA Style 7 requirements

Research writing in this repository uses APA Style, 7th edition, for author-date citations and references. The following rules apply:

### 5.1 In-text citations

- Use author and year for paraphrased claims.
- For one author, use the surname and year: `(Lin, 2022)`.
- For two authors, use `and` in a narrative citation and `&` in a parenthetical citation: `Doshi and Hauser (2024)`; `(Doshi & Hauser, 2024)`.
- For three or more authors, use the first author's surname followed by `et al.` from the first citation: `(Maharana et al., 2024)`.
- Put the year immediately after the author in narrative citations.
- For a parenthetical citation with multiple works, order works alphabetically by first author and separate them with semicolons.
- Include a citation close enough to the claim that readers can tell which evidence supports it.
- Do not use a citation as decoration. The cited source must support the specific claim being made.

### 5.2 Reference list

- Use one section titled **References** for each research paper or dossier.
- Include every source cited in the text, and do not include uncited works in the formal reference list.
- Alphabetize entries by the first author's surname or the full name of a group author.
- Preserve the authors' published order. In reference entries, invert surnames and use initials.
- Use sentence case for article, report, and preprint titles; italicize journal titles and volume numbers.
- Include issue numbers in parentheses when available, page ranges or article numbers, publisher details where required, and a DOI as a URL when one exists.
- Do not include both a DOI and a duplicate URL.
- Do not add a period after a DOI or URL.
- Use retrieval dates only for unarchived content designed to change over time, where the retrieval date is necessary.
- For more than 20 authors, list the first 19 authors, an ellipsis, and the final author.
- Identify preprints, software, and datasets with the correct source type.
- Assign year suffixes such as 2025a and 2025b only when the same author or author group has multiple works in the same year; use the same suffixes in the in-text citations.

The APA Style guidance on citations and reference entries is available from the [APA Style in-text citation guide](https://apastyle.apa.org/style-grammar-guidelines/citations) and the [APA Style reference guide](https://apastyle.apa.org/instructional-aids/reference-guide). Markdown cannot reproduce every page-layout feature of a typeset APA paper, such as a true hanging indent and double spacing. The repository therefore follows APA author-date and bibliographic conventions in Markdown; any formal typeset manuscript should apply the full page-formatting rules.

## 6. Software sources

Software repositories may be cited as implementation references when their existence, structure, or documented features are relevant. They do not establish that an implementation is effective. The current public-facing dossiers retain project names and links, not copied README passages or source code. Where an empirical finding is attributed to research, cite the paper rather than a software repository alone.

## 7. Recommended record for future research updates

For each new research update, maintain a source log with these fields:

| Field | Required information |
|---|---|
| Research topic | Which HONESTLY principle or decision the source informs. |
| Search date | Date the source was located or rechecked. |
| Search location | Database, publisher site, proceedings, official documentation, repository, or community forum. |
| Search query | Exact query or search terms used. |
| Source record | Author/group, year, title, venue, DOI or stable URL. |
| Source type | Peer-reviewed paper, preprint, official documentation, software, or dataset. |
| Selection reason | Why the source is relevant to the question. |
| Evidence extracted | Finding used, sample, model/version, method, and outcome measure. |
| Limitations | Author-stated limitations and additional applicability limits. |
| Citation check | Whether the metadata and the claim were checked against the primary source. |
| Reviewer | Person who checked the record and date of review. |

For a future systematic review, define the question, protocol, databases, search strings, inclusion and exclusion criteria, deduplication procedure, screening process, extraction fields, and critical appraisal before screening begins. Preserve counts and exclusion reasons. Use a reporting framework appropriate to the review design; do not label a narrative review as systematic.

## 8. Research integrity and revision policy

Follow the separate [Research rights and reuse policy](RIGHTS_AND_REUSE.md) when incorporating third-party research, software, datasets, or other material. Keep source ownership distinct from project-authored analysis.

- Keep evidence, interpretation, design choices, and hypotheses distinct.
- Preserve negative, mixed, and null findings.
- Do not claim that HONESTLY improves a behavior until an evaluation directly measures that behavior against a baseline.
- State the model, host, version, settings, date, task set, and tools for every behavioral test.
- Do not publish private conversations, personal data, credentials, or identifiable user records as examples or evaluation data.
- Prefer synthetic examples or carefully redacted material.
- Correct bibliographic errors at the source entry and update all corresponding in-text citations.
- Date material research updates and keep the change history reviewable.

## References

American Psychological Association. (n.d.). *In-text citations*. APA Style. https://apastyle.apa.org/style-grammar-guidelines/citations

American Psychological Association. (n.d.). *Reference guide for journal articles, books, and edited book chapters*. APA Style. https://apastyle.apa.org/instructional-aids/reference-guide

Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., Shamseer, L., Tetzlaff, J. M., Akl, E. A., Brennan, S. E., Chou, R., Glanville, J., Grimshaw, J. M., Hróbjartsson, A., Lalu, M. M., Li, T., Loder, E. W., Mayo-Wilson, E., McDonald, S., . . . Moher, D. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. *BMJ, 372*, Article n71. https://doi.org/10.1136/bmj.n71
