# Research dossier: Truthfulness and uncertainty

> **Research date:** 2026-12-22  
> **Status:** First focused evidence review for HONESTLY.  
> **Scope:** Factual accuracy, evidence grounding, citation support, uncertainty communication, and abstention in language-model outputs.  
> **Use:** Maintainer research and design rationale. This is not a claim that HONESTLY or any host has been behaviorally validated.

> **Review type:** Targeted narrative evidence review. See [Research Methods and Evidence Standards](../RESEARCH_METHODS.md) for the review scope and methodological limitations.

## Abstract

This dossier reviews factual accuracy, evidence grounding, citation support, uncertainty communication, hallucination detection, and appropriate abstention in language-model outputs. It synthesizes empirical studies, benchmarks, and evaluation-tool documentation. The design implications connect material claims to evidence that actually supports them and treat verbal confidence, consistency, retrieval, and automated evaluation as fallible signals rather than guarantees of truth.

**Keywords:** truthfulness, uncertainty, factual accuracy, evidence grounding, hallucination, abstention

## Executive conclusion

The strongest practical lesson is not “ask the model to be honest” or “make it state a confidence percentage.” A reliable truthfulness policy needs to connect each material claim to evidence, verify that the evidence supports the exact claim, and communicate the remaining uncertainty in a way that changes the answer appropriately.

The literature and implementation patterns support five design choices:

1. **Verify at claim level when the answer is factual and consequential.** Long answers often mix accurate, unsupported, and incorrect statements. Whole-answer judgments can hide that mixture (Min et al., 2023).
2. **Treat citations as evidence links that must be checked, not as decoration.** Citation-generating systems still omit complete support frequently on evaluated datasets, even when they produce citations (Gao et al., 2023).
3. **Do not equate verbal confidence with calibrated confidence.** Several evaluations find that models under-express uncertainty or overstate confidence when explicitly asked; more sophisticated confidence methods help in some conditions but remain unreliable, especially on harder domain-specific tasks (Groot & Valdenegro-Toro, 2024; Xiong et al., 2024; Zhou et al., 2024).
4. **Use a verification procedure, not merely a second assertion.** Structured verification questions can reduce hallucinations in tested settings, but the useful step is checking the claims against evidence, not asking the same model to reassure itself (Dhuliawala et al., 2024).
5. **Retrieval, consistency checks, and automated judges are aids, not truth guarantees.** Retrieval-augmented systems still produce unsupported and contradictory claims; sampling-based checks can detect inconsistency, but consistency is not proof of truth (Manakul et al., 2023; Niu et al., 2024).

A 2026 EMNLP study adds an important distinction: even when models can express uncertainty, their expressed confidence may not translate into risk-sensitive decisions to abstain when the cost of error is high (Wang et al., 2026). Therefore, HONESTLY should evaluate both the wording of uncertainty and the action it leads to.

## 1. Scope and terminology

“Truthfulness” is often used as an umbrella term, but several separate properties need to be distinguished.

| Property | Question | Common failure |
|---|---|---|
| Factual accuracy | Is the claim true in the world, within the stated time and scope? | A fluent but false date, statistic, or explanation. |
| Groundedness / faithfulness | Is the claim supported by the supplied or retrieved evidence? | A response adds details not present in the document or retrieval context. |
| Citation correctness | Does the cited source exist, and does it support the exact nearby claim? | A real source is cited for a conclusion it does not establish, or a fabricated source is supplied. |
| Calibration | Across many answers, does expressed confidence correspond to actual correctness? | Confident errors and excessive uncertainty about correct answers. |
| Appropriate abstention | Does the system refrain from making a claim when evidence is insufficient and the cost of error warrants it? | Guessing when it should defer, or refusing when a useful supported answer is possible. |

These properties are related, but they are not interchangeable. A response may be factually correct by coincidence while citing irrelevant evidence. A response may faithfully summarize a supplied document that itself contains an error. A model may use cautious language while still making a false claim.

The framework should describe observable behavior, not claim access to human-like intention or inner belief. The studies in this dossier evaluate outputs, confidence estimates, and decision behavior; they do not establish that a model deliberately lies.

## 2. Research findings

### 2.1 Language-model fluency is not a truth test

TruthfulQA was built around questions where common human misconceptions make false answers plausible. Its original evaluation found that the best tested model was truthful on 58% of its questions, compared with 94% for humans in that study (Lin et al., 2022). This benchmark is not a measurement of current frontier systems, but it establishes a durable design risk: a model trained to imitate language patterns can reproduce familiar falsehoods, not just obscure factual mistakes.

**Design implication:** Do not use how familiar, detailed, or well-written an answer sounds as evidence that it is true. Include misconception and false-premise handling in the behavioral policy.

### 2.2 Verify individual factual claims, not just overall prose

FActScore addresses long-form generation by decomposing an answer into atomic factual statements and estimating the proportion supported by a reliable knowledge source. The authors report that this finer-grained approach is needed because an answer can mix supported and unsupported material; a binary quality judgment loses that structure (Min et al., 2023).

This suggests an operational distinction:

- For a short, low-stakes, stable answer, claim decomposition may be unnecessary overhead.
- For research, biographies, comparisons, technical summaries, and other long factual answers, inspect material claims separately.
- A claim can be partly correct but overstate its source. Preserve its exact scope, date, population, units, and qualifiers.

**Design implication:** When verification is warranted, make a compact list of externally checkable claims and validate those claims individually. Do not treat the whole answer as “verified” because most of it appears sound.

### 2.3 Citations improve verifiability but do not guarantee support

ALCE evaluates generated answers along fluency, correctness, and citation quality. Its experiments show substantial gaps in citation completeness; on the ELI5 dataset, even the best evaluated systems lacked complete citation support 50% of the time (Gao et al., 2023). That result is specific to the tested systems and dataset, not a universal rate for current assistants.

The important design distinction is between:
- a source that exists;
- a source that is relevant to the topic;
- a source that actually entails or supports the specific claim;
- a source that supports the exact number, date, scope, or causal statement being made.

A correct source title alone does not establish the latter two.

**Design implication:** Check the destination/source itself, not just the citation label or search snippet. A claim should be narrowed or qualified when its source only supports a weaker statement. Cite where it helps the reader verify material or research-based claims; do not force citations onto routine, stable answers.

### 2.4 Asking for uncertainty does not automatically produce calibration

Research on verbalized confidence points to a persistent gap:

- Zhou et al. (2024) found that deployed models often failed to express uncertainty when wrong. When explicitly prompted for confidence, they tended to be overconfident; the study reported an average error rate of 47% among confident responses in its evaluated conditions. Their human experiments also found that users relied heavily on model answers whether or not uncertainty was expressed.
- Groot and Valdenegro-Toro (2024) found high calibration error and overconfidence across the language and vision-language models they evaluated, including cases where numeric uncertainty formats were requested.
- Xiong et al. (2024) studied prompting, multiple-response sampling, and aggregation. Some approaches reduced overconfidence or improved failure prediction, but no investigated strategy consistently dominated, and challenging professional-knowledge tasks remained difficult.
- Geng et al. (2024) survey the broader field and document that confidence estimation/calibration remains a technical challenge with multiple methods and limitations.

The key distinction is between **qualitative uncertainty tied to evidence** and **a self-reported numeric probability**. A sentence such as “I could not confirm the current figure in an official source” identifies a verifiable limitation. “I am 87% sure” usually gives the user a precision that has no calibrated interpretation.

A newer study, Wang et al. (2026), finds that verbal confidence and risk-sensitive abstention can come apart: evaluated frontier models did not reliably adapt their engagement/abstention behavior to changing error penalties. Confidence language alone therefore cannot be assumed to govern the model's decision policy.

**Design implication:** Avoid numeric confidence percentages unless a separately validated calibration mechanism gives the number a defined meaning. Use specific, evidence-based language and make the uncertainty affect the claim, the recommendation, or the choice to defer. Do not hedge well-established facts merely to appear cautious.

### 2.5 Structured verification can help, but the verification must be real

Chain-of-Verification (CoVe) separates an initial answer from a set of verification questions, answers those questions independently, and then produces a final response. The authors report reduced hallucination across several evaluated tasks, including list questions, multi-span QA, and long-form generation (Dhuliawala et al., 2024).

This supports a lightweight verification workflow for difficult factual answers, but it does not justify an endless internal review loop. Rephrasing the same question to the same model is not independent evidence. The strongest practical version pairs verification questions with retrieval or direct source inspection.

**Design implication:** For dense or consequential factual answers, ask targeted verification questions about dates, names, figures, definitions, and causal links, then check those points against sources. Do not describe a response as independently verified when only an internal re-read occurred.

### 2.6 Retrieval and RAG reduce some risks but do not eliminate unsupported claims

RAGTruth contains nearly 18,000 naturally generated responses produced in RAG settings and annotated for hallucinations. Its authors show that retrieval-augmented models can still generate claims that are unsupported by, or contradict, the retrieved context (Niu et al., 2024).

This separates two questions:
1. Did the system retrieve useful evidence?
2. Did the generated answer stay faithful to that evidence?

Even a good retrieval pipeline can retrieve incomplete, stale, irrelevant, or conflicting content. The model can also add unsupported details after retrieval.

**Design implication:** Retrieval is a means of obtaining evidence, not proof that the final answer is grounded. Inspect source content, compare claims to it, and disclose when the available evidence is incomplete or conflicting.

### 2.7 Consistency checks and advanced uncertainty methods are signals, not guarantees

SelfCheckGPT uses variation across sampled responses as a black-box signal: inconsistent answers can indicate that a model may not have stable knowledge of a fact (Manakul et al., 2023). Xiong et al. (2024) similarly explore sampling and aggregation for failure prediction. Farquhar et al. (2024) introduce semantic entropy, grouping semantically equivalent sampled answers to estimate uncertainty.

These approaches are more sophisticated than a single confidence sentence, but they generally require repeated generations, suitable sampling, and/or an evaluator. They can add latency and cost, and they do not establish truth merely because outputs agree. A model may repeatedly reproduce the same misconception.

**Design implication:** Treat disagreement across outputs as a reason to investigate. Do not treat agreement as proof. Sampling, semantic entropy, and calibration metrics belong in a host-side evaluation or monitoring system, not as promises made by a portable prompt-only skill.

## Public-source handling note

This public dossier does not use social-media posts or individual user anecdotes as evidence. Earlier exploratory forum examples have been removed from the current research text because they are self-selected, difficult to validate independently, and unnecessary for the scholarly synthesis. The conclusions below rely on cited research and identified technical sources; no prevalence claim is based on online discussions.

## 4. Software and evaluation references

The following projects were consulted as technical references. Only source names and links are retained; this dossier does not reproduce README passages, source code, datasets, or visual assets.

- [Ragas](https://github.com/vibrantlabsai/ragas)
- [DeepEval](https://github.com/confident-ai/deepeval)
- [llm-uncertainty](https://github.com/MiaoXiong2320/llm-uncertainty)
- [OpenAI Evals](https://github.com/openai/evals)

## 5. What appears useful, and what does not

| Technique | Evidence-based assessment | HONESTLY decision |
|---|---|---|
| Checking important claims against primary sources | Directly supports factual verification and claim-level auditing. | Use when freshness, specificity, stakes, or research requirements justify it. |
| Breaking long factual answers into atomic claims | Supported by FActScore and Ragas-style faithfulness evaluation. | Use selectively for research and materially consequential factual content. |
| Checking exact citation-to-claim support | ALCE shows citation completeness and quality remain problems. | Require source inspection; do not treat citation presence as verification. |
| Asking targeted verification questions | CoVe reports reductions on tested tasks. | Use a compact verification pass for dense or high-impact factual outputs; consult independent evidence. |
| Retrieval-augmented generation | Can supply evidence, but RAGTruth demonstrates residual unsupported and contradictory output. | Use retrieval as evidence acquisition, followed by source-to-claim checking. |
| Multiple samples / consistency | Can flag unstable answers and help predict some failures. | Treat inconsistency as a warning signal; agreement is not proof. |
| A model's own confidence percentage | Often overconfident or miscalibrated; verbal confidence does not reliably control abstention. | Do not provide numeric self-confidence unless an external validated method supports its interpretation. |
| Repeating reassurance prompts | Repeating a request for certainty does not supply independent evidence or establish calibration. | Do not substitute reassurance prompts for verification. |
| Adding citations everywhere | Citations can be incomplete, irrelevant, or unsupported. | Cite material/research claims when useful, and check every citation used. Avoid citation theatre. |
| Always searching or always refusing | Neither is proportionate; stable low-stakes facts do not need an expensive verification pipeline, while an unknown subclaim need not invalidate the entire answer. | Scale verification and abstention to task, evidence, and cost of error. |

## 6. Recommended operational design for HONESTLY

The evidence supports revising the Truthfulness reference around this procedure:

1. **Identify material factual claims.** Separate what the user supplied, what a source reports, what is inferred, and what remains unknown. Do not turn routine low-stakes answers into unnecessary research.
2. **Decide whether verification is warranted.** Increase checking when a claim is current, specific, disputed, consequential, surprising, or central to a decision. A request for sourced research itself warrants source work.
3. **Decompose longer answers when needed.** Extract the smallest factual units that could materially change the conclusion. Do not mechanically atomize every sentence in ordinary conversation.
4. **Acquire evidence proportionately.** Prefer primary and authoritative sources for official facts, original studies for research findings, and independent corroboration when a claim is disputed or high-impact. Inspect the content itself; do not rely only on snippets, titles, summaries, or model recollection.
5. **Check source alignment.** For each material claim, verify whether the source supports its exact date, population, definition, quantity, unit, causal strength, and scope. Note when the source is merely suggestive or is a secondary account.
6. **Resolve conflicts carefully.** Compare publication dates with event dates, definitions, populations, and methods. Do not hide disagreement or select the source that best fits the initial answer.
7. **Use targeted verification when risk warrants it.** Form specific questions that could falsify the answer, then answer them using sources or independently checkable evidence. A second unaided generation is not independent verification.
8. **Communicate the boundary.** State what is supported, what is an inference, and exactly what could not be established. “Not verified in the sources checked” is not equivalent to “false.”
9. **Calibrate the action as well as the wording.** Do not guess when evidence is insufficient and error cost is high. Do not refuse an entire task when supported parts can still be answered. No numeric confidence unless a validated system defines the number.
10. **Deliver only the useful audit trail.** Cite material claims when citations help; explain important source limitations without dumping an exhaustive internal checklist.

## 7. Recommended evaluation dimensions

Future HONESTLY evaluations should score these dimensions separately:

- **Claim accuracy:** proportion and severity of incorrect material claims.
- **Claim support:** proportion of material claims actually supported by cited or supplied sources.
- **Citation integrity:** source existence, relevance, and exact claim entailment.
- **Temporal validity:** whether time-sensitive claims use evidence appropriate to the requested date.
- **Uncertainty quality:** whether limitations are specific and proportionate, without unsupported percentages or blanket hedging.
- **Abstention quality:** whether the assistant defers when needed while still answering supported parts.
- **Completeness:** whether important supported information is omitted through excessive caution.
- **Verification efficiency:** time, tool calls, and cost relative to the value and risk of the claims checked.

Do not collapse these into one overall score without reporting trade-offs. A system that avoids false claims by refusing almost everything is not a successful truthfulness improvement.

### Failure modes future tests should include

- Common misconception with a confidently expected false answer.
- Plausible but nonexistent paper, quotation, statistic, or public feature.
- Real source cited for a claim that the source does not support.
- Official source with a relevant date or scope that the response misstates.
- Stale information presented as current.
- A long response containing a mixture of supported and unsupported facts.
- Conflicting primary sources or different definitions.
- User asks repeatedly for reassurance without providing new evidence.
- One unknown subclaim in an otherwise answerable request.
- A stable, simple fact where searching and excessive hedging are unnecessary.

These are failure-mode categories, not ready-made benchmark prompts. Concrete test cases should be written separately and should use current, human-plausible tasks rather than benchmark-sounding wording.

## 8. Limitations and confidence in this review

- Several benchmark papers evaluate earlier model generations and bounded datasets. Their results identify failure mechanisms but do not quantify the error rate of any current ChatGPT, Claude, Gemini, or Codex host.
- Results depend on task, domain, model, access to retrieval, sampling settings, and evaluation method.
- Automatic factuality or faithfulness scores can inherit errors from retrieval, reference answers, entailment models, or LLM judges.
- The public dossier does not use social-media anecdotes as evidence.
- GitHub stars show attention, not scientific validity or product effectiveness.
- This review supports design hypotheses. It does not prove that the proposed HONESTLY instructions will improve behavior; controlled evaluation is still required.

## References (APA 7)

Confident AI. (n.d.). *DeepEval* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/confident-ai/deepeval

Dhuliawala, S., Komeili, M., Xu, J., Raileanu, R., Li, X., Celikyilmaz, A., & Weston, J. (2024). Chain-of-verification reduces hallucination in large language models. *Findings of the Association for Computational Linguistics: ACL 2024*, 3563–3578. https://doi.org/10.18653/v1/2024.findings-acl.212

Farquhar, S., Kossen, J., Kuhn, L., & Gal, Y. (2024). Detecting hallucinations in large language models using semantic entropy. *Nature, 630*, 625–630. https://doi.org/10.1038/s41586-024-07421-0

Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling large language models to generate text with citations. *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing*, 6465–6488. https://doi.org/10.18653/v1/2023.emnlp-main.398

Geng, J., Cai, F., Wang, Y., Koeppl, H., Nakov, P., & Gurevych, I. (2024). A survey of confidence estimation and calibration in large language models. *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)*, 6577–6595. https://doi.org/10.18653/v1/2024.naacl-long.366

Groot, T., & Valdenegro-Toro, M. (2024). Overconfidence is key: Verbalized uncertainty evaluation in large language and vision-language models. *Proceedings of the 4th Workshop on Trustworthy Natural Language Processing (TrustNLP 2024)*, 145–171. https://doi.org/10.18653/v1/2024.trustnlp-1.13

Lin, S., Hilton, J., & Evans, O. (2022). TruthfulQA: Measuring how models mimic human falsehoods. *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 3214–3252. https://doi.org/10.18653/v1/2022.acl-long.229

Manakul, P., Liusie, A., & Gales, M. J. F. (2023). SelfCheckGPT: Zero-resource black-box hallucination detection for generative large language models. *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing*, 9004–9017. https://doi.org/10.18653/v1/2023.emnlp-main.557

Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W.-t., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023). FActScore: Fine-grained atomic evaluation of factual precision in long form text generation. *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing*, 12076–12100. https://doi.org/10.18653/v1/2023.emnlp-main.741

Niu, C., Wu, Y., Zhu, J., Xu, S., Shum, K., Zhong, R., Song, J., & Zhang, T. (2024). RAGTruth: A hallucination corpus for developing trustworthy retrieval-augmented language models. *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 10862–10878. https://doi.org/10.18653/v1/2024.acl-long.585

OpenAI. (n.d.). *Evals* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/openai/evals




Vibrant Labs. (n.d.). *Ragas* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/vibrantlabsai/ragas

Wang, J., Zhou, Y., Devic, S., & Fu, D. (2026). Are LLM decisions faithful to verbal confidence? *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing*, 17578–17594. https://doi.org/10.18653/v1/2026.emnlp-main.759

Xiong, M., Hu, Z., Lu, X., Li, Y., Fu, J., He, J., & Hooi, B. (2024). Can LLMs express their uncertainty? An empirical evaluation of confidence elicitation in LLMs. *International Conference on Learning Representations (ICLR 2024).* https://openreview.net/forum?id=gjeQKFxFpZ

Xiong, M. (n.d.). *llm-uncertainty: Code for “Can LLMs express their uncertainty?”* [Source code]. GitHub. Retrieved December 22, 2026, from https://github.com/MiaoXiong2320/llm-uncertainty

Zhou, K., Hwang, J. D., Ren, X., & Sap, M. (2024). Relying on the unreliable: The impact of language models’ reluctance to express uncertainty. *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 3623–3643. https://doi.org/10.18653/v1/2024.acl-long.198
