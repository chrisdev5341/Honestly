# Research rights and reuse policy

**Status:** Risk-reduction policy for the HONESTLY research documents. This page is not legal advice or a guarantee of non-infringement.

## 1. Purpose and ownership boundary

The research sources discussed by HONESTLY are not owned by the project maintainer. Their articles, books, preprints, datasets, benchmark materials, software, documentation, and forum posts remain subject to the rights and licences of their respective authors, publishers, developers, and other rights holders.

HONESTLY's research documents are intended to contain project-authored selection, analysis, synthesis, and design implications. They use bibliographic facts, source identifiers, links, and concise summaries written in independent wording. Citing a source does not transfer ownership or grant permission to reproduce the source itself.

## 2. What the current public-facing research keeps

The revised research documents retain:
- author, title, year, publication venue, DOI, and stable source links as bibliographic information;
- concise descriptions of research questions, methods, results, and limitations, written in the project's own wording and attached to citations;
- original comparisons, cautions, and design implications for HONESTLY;
- software project names and links as implementation references, not as a licence to reuse their code or documentation.

The current revision removes social-media and practitioner-post examples from the research text. It also removes extended descriptions of software README material and replaces them with short source identifiers and links.

The current research documents are not intended to include copied article abstracts or full text, publisher figures or tables, screenshots, source-code excerpts, dataset extracts, or copied forum-post text. Any future inclusion of such material requires a separate licence or a clear legal basis.

## 3. Rules for summarising and paraphrasing

For each claim based on a source:
1. Read the original paper, official record, or relevant source page where possible; do not rely solely on another AI summary.
2. Describe the finding in independently written language. Do more than swap a few synonyms or follow the source sentence structure.
3. Keep the summary proportionate to the purpose and do not reproduce the source's expressive details, extended examples, or abstract wording.
4. Cite the creator and source close to the claim. Make it clear where the source's finding ends and HONESTLY's interpretation begins.
5. State the task, population, model, date, and limits when they change what can be inferred.
6. If the source or claim cannot be checked, say so and do not rely on it as a central finding.

A short factual account of a study is not the same as republishing the study. It still needs to be accurate, properly attributed, and expressed independently.

## 4. Direct quotations, figures, datasets, and software

Avoid direct quotations in the research dossiers unless the exact wording is necessary for criticism or analysis. Under Dutch quotation rules, a quotation must serve a legitimate purpose, be proportionate to that purpose, identify the source and creator, and come from a work lawfully made public. If a proposed use does not clearly fit those conditions, obtain permission or remove it.

Do not copy tables, figures, photographs, diagrams, source-code fragments, or dataset records merely because they are accessible online. Check the original licence and terms. For software, link to the repository when discussing an implementation; if code is actually reused, comply with that project's licence and preserve required notices.

## 5. AI-assisted drafting and project authorship

If generative AI is used to draft, summarise, or edit research text, a human maintainer must verify the source claims, independently assess the wording, make meaningful editorial choices, and accept responsibility for the final material. Keep a private record of the human work, source checks, and any material AI assistance.

Do not assume that a prompt alone makes all generated wording the user's copyright. Under Dutch and EU copyright principles, protection depends on sufficient human creative choices being reflected in the final expression. The precise assessment is fact-specific. This policy does not certify who owns any particular passage.

## 6. Required follow-up review after repository publication

The source repository and first alpha pre-release (`v0.1.0-alpha.1`) are now public. The release workflow required explicit confirmation of a trusted-adult review of the distributable package and public profile. Those confirmations do not constitute independent legal advice or a guarantee of non-infringement. Before subsequent versioned releases, the maintainer and a trusted adult reviewer should still:
- check the source and licence for each non-bibliographic item included in the repository and Skill package;
- compare substantial summaries against the original sources to identify overly close wording or structure;
- verify every important claim and bibliographic record against a primary source;
- confirm that no unlicensed full-text passage, abstract, image, table, code, or dataset content is included;
- confirm that the Apache-2.0 licence is applied only to project material the maintainer is entitled to license;
- record unresolved items and remove them rather than assuming that a citation fixes the issue.

This is a risk-reduction process, not a promise that the project is "100% safe." Final legal clearance requires review of the actual files, sources, licences, and circumstances by a qualified human reviewer.

## 7. History and public visibility

This repository was created from a reviewed snapshot of the current files, with no old Git commits, branches, tags, or pull requests imported. Its Git history therefore does not contain the earlier research versions or the historical PR #1 discussion.

The former working repository is retained separately as `Honestly-archive-2`. It remains private because earlier commits and closed PR #1 contain previous research versions and third-party forum references. Keep that archive private if the requirement is that those earlier materials must not be publicly accessible.

A clean Git history is a visibility measure, not legal clearance. The broader source-by-source review described above remains outstanding after the initial repository publication and alpha release. Editing the current files or starting a clean repository does not establish that every summary, reference, or third-party element was lawful to publish. Complete this review before subsequent versioned releases or further distributions.

## 8. Reference guidance

- University of Groningen Library, [Copyright – the basics](https://www.rug.nl/library/publish/copyright/copyright-basics): copyright ownership, permission, paraphrasing, and citation.
- TU Delft Library, [Researcher copyright questions and answers](https://www.tudelft.nl/library/support/copyright/researcher-copyright-answers): quotation, paraphrasing, summarising, and source attribution.
- Government of the Netherlands, [Government-wide vision on generative AI](https://www.government.nl/binaries/government/documenten/parliamentary-documents/2024/01/17/government-wide-vision-on-generative-ai-of-the-netherlands/Government-wide%2Bvision%2Bon%2Bgenerative%2BAI%2Bof%2Bthe%2BNetherlands.pdf): high-level discussion of human creative contribution and generative-AI output.
- GitHub Docs, [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository): the limits and side effects of rewriting repository history.

These references explain general principles; they do not decide whether a specific HONESTLY file is lawful to publish.
