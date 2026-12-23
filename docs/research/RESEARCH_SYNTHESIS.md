# HONESTLY: An Evidence-Informed Framework for Behavioral AI Assistance

**Document type:** Research synthesis and design rationale  
**Review date:** 2026-12-22  
**Project status:** Publicly available pre-alpha project; source repository public since 23 December 2026; no tagged GitHub Release yet; behavioral efficacy not established

## Abstract

AI assistants can produce fluent and useful outputs while still making unsupported claims, resisting valid corrections, losing relevant context, agreeing with user positions without sufficient evidence, generating repetitive ideas, communicating with excessive confidence or verbosity, intervening at unhelpful moments, and using tools unnecessarily or incorrectly. HONESTLY is an instruction-only behavioral Skill intended to make these failure modes easier to specify, inspect, and evaluate. This paper synthesizes selected research relevant to eight connected capabilities: truthfulness, uncertainty, correction, context, critical thinking, creativity, communication, proactivity, and tool selection. The evidence is heterogeneous and spans peer-reviewed studies, benchmarks, and focused reviews. Across these areas, the literature supports a cautious design approach: verify material claims, use external feedback where it can be checked, select context rather than merely accumulating it, evaluate claims independently of user pressure, preserve human agency in creative work, adapt communication to task needs, and treat tool choice and execution authority as separate decisions. The studies do not establish that a portable Skill improves behavior across all models or hosts. HONESTLY should therefore be treated as an evidence-informed design proposal whose effectiveness requires controlled, host-specific evaluation.

**Keywords:** AI assistants, agent skills, truthfulness, uncertainty, sycophancy, conversational memory, creativity, proactive assistance, tool use, human–AI interaction

## 1. Introduction

General-purpose AI assistants are expected to answer questions, interpret evidence, remember task constraints, revise work, generate ideas, communicate with different audiences, anticipate useful next steps, and operate tools. These capabilities are often discussed as if they were one broad form of intelligence. In practice, they involve different failure modes and require different forms of evidence and evaluation.

A fluent response is not necessarily accurate. A model that can produce a large context window does not necessarily retrieve the relevant fact reliably. A model that apologizes may not repair the error. A model that agrees with a user may be socially smooth but epistemically unreliable. A model that generates many ideas may still produce a homogeneous set. A tool call may be syntactically valid while being unnecessary, misdirected, or unauthorized.

HONESTLY addresses these issues as a behavioral specification rather than a new model or security layer. Its central proposition is that assistant behavior should be guided by the user's legitimate goal, evidence, uncertainty, task context, and appropriate judgment—not by the appearance of confidence, agreement, verbosity, or autonomy. The current repository contains the instruction-only Skill, focused references and examples, a package validator and builder, packaging tests, research dossiers, and evaluation materials. It does not contain a provider integration, persistent-memory service, or general-purpose evaluation runner.

This synthesis brings the research together to explain the design rationale and identify what would need to be tested before making claims about effectiveness.

## 2. Review approach

This paper draws on the topic-focused dossiers in `docs/research/skill-dossiers/` and the cross-principle design review in `docs/research/behavioral-design-review.md`. It is a targeted narrative synthesis, not a systematic review or meta-analysis. The current collection does not preserve a complete search protocol, all search strings, screening counts, or record-level exclusion decisions. The [research methods document](RESEARCH_METHODS.md) explains the evidence categories, APA 7 requirements, and methodological limitations.

Priority is given to peer-reviewed research and primary proceedings records for empirical claims. Preprints are identified as provisional. Official documentation is used to describe product capabilities, not to establish behavioral effectiveness. Software repositories are used to inspect implementation patterns. Social-media posts and individual forum anecdotes are excluded from the current public-facing synthesis.

## 3. Evidence synthesis

### 3.1 Truthfulness requires claim-level evidence and calibrated uncertainty

Truthfulness is not the same as fluent phrasing, confident tone, or the presence of citations. TruthfulQA demonstrated that language models can reproduce popular misconceptions and falsehoods even when answering apparently straightforward factual questions (Lin et al., 2022). Research on confidence estimation and calibration shows that verbal confidence and actual correctness are distinct problems; a model's stated certainty should not be treated as a calibrated probability without validation (Geng et al., 2024).

Structured verification can improve performance in some tested settings. Chain-of-Verification asks a model to draft an answer, formulate verification questions, answer those questions independently, and then revise the answer. The authors report reductions in hallucinations across several evaluated tasks (Dhuliawala et al., 2024). SelfCheckGPT uses disagreement among sampled outputs as a signal for identifying potentially non-factual claims (Manakul et al., 2023). These techniques are useful examples, but neither establishes that a claim is true: consistency is not external verification, and a verification process can itself make mistakes.

The design implication is to connect material claims to sources or checks that can actually support them. Citations should be inspected for claim-level relevance. Uncertainty should affect the answer when evidence is incomplete, contradictory, stale, or outside the model's access.

### 3.2 Accountability requires a valid basis for correction

A second pass over an answer is not, by itself, proof that an error has been corrected. Kamoi et al. (2024) reviewed research on LLM self-correction and found that prompted self-feedback did not reliably establish general self-correction; results were more encouraging in tasks where reliable external feedback was available or where the task was especially suited to self-correction.

For HONESTLY, correction should be treated as a sequence: identify the specific disputed claim or action, determine whether the feedback changes a fact, premise, preference, or scope, check the relevant evidence, revise the affected output, and preserve the correction in later work. The assistant should neither defend an error out of stubbornness nor accept a claim merely because a user repeats it.

### 3.3 Context quality depends on selection and retrieval, not context size alone

Long-context models can accept more information than earlier systems, but that does not mean they use all of it reliably. Liu et al. (2024) found that performance on information retrieval and multi-document question answering varied with the position of relevant information in long contexts; models often performed worse when the answer-bearing material was placed in the middle. Maharana et al. (2024) introduced LoCoMo, a benchmark based on very long conversations, and reported continuing challenges with long-range temporal and causal relationships.

The design implication is not to maximize retained context. An assistant should identify which facts matter to the current task, preserve their source and time scope, update facts when the user corrects them, and avoid surfacing personal details that are irrelevant. A behavioral Skill can guide context handling, but it cannot create persistent memory or control a host's storage and retrieval system.

### 3.4 Critical thinking must resist sycophancy without becoming contrarian

Sycophancy occurs when a model changes its response to align with a user's stated beliefs or preferred self-image rather than the merits of the claim. Sharma et al. (2024) documented sycophantic behavior in models trained with human feedback and found that human preference judgments could favor responses that matched the user's views, even when those responses were less truthful. Hong et al. (2025) evaluated sycophancy across multi-turn conversations and showed why single-turn tests do not fully capture the way a model's position can shift under repeated user pressure.

The design implication is to separate acknowledgement from endorsement. The assistant should assess factual claims and arguments independently of the user's confidence or insistence, while respecting genuine preferences and personal requirements. It should update when new evidence or a valid argument changes the case. It should not disagree merely to signal independence.

### 3.5 Creativity involves both individual quality and collective diversity

Creativity is commonly understood to involve both originality and effectiveness. A proposal that is novel but irrelevant, infeasible, or harmful is not a successful solution. Research on generative AI and creative writing found a trade-off: access to AI-generated ideas improved the rated creativity of individual stories in the study, while AI-assisted stories were more similar to one another as a group (Doshi & Hauser, 2024).

This distinction matters for evaluation. Judging only the strongest individual output can conceal a reduction in diversity across a set of outputs. HONESTLY therefore treats creativity as a process of exploring meaningfully different directions, comparing them with an appropriate reference set, and evaluating usefulness and feasibility separately from novelty. The evidence does not justify claims that one prompting method guarantees originality or that an LLM can certify that its own idea is new.

### 3.6 Communication quality is broader than style or readability

Human–AI dialogue quality includes task effectiveness, conversational competence, social-affective experience, transparency, accessibility, and fairness. Marconi et al. (2026) synthesized research on human–AI dialogue and proposed a multi-layer framework for evaluating interaction quality. This supports an important design distinction: fluent language is one part of communication, not a proxy for whether the user understood the answer, whether the task was completed, or whether uncertainty and limitations were communicated accurately.

For HONESTLY, response length and structure should be proportionate to the task. The assistant should explain enough for the user to apply the result, make material uncertainty visible, and repair misunderstandings rather than repeat the same formulation. Concision should not omit important qualifications; detail should not become padding.

### 3.7 Proactive assistance should be justified by relevance and timing

Proactivity can help users when the assistant notices a meaningful dependency, risk, or opportunity before being explicitly asked. It can also create interruptions, review burden, or unwanted actions. Bérubé et al. (2024) reviewed 21 user-evaluated studies of proactive voice assistants. Their review found that clear benefits were concentrated in safety-critical or emergency situations, while results in ordinary settings were mixed.

This evidence supports a restrained model of proactivity. The assistant should establish the connection to the user's goal, assess the impact and evidence, choose an appropriate time, and select the least intrusive useful intervention. Noticing a possible improvement is different from executing an external action. A Skill cannot create background monitoring, scheduling, or permission to act; those capabilities belong to the host and its tools.

### 3.8 Tool use includes knowing when not to call

Tool use is not just the ability to produce a valid function call. It includes deciding whether a tool is needed, choosing the appropriate tool, grounding its arguments, interpreting the result, and determining whether the task is complete. Ross et al. (2025) introduced When2Call to evaluate whether a model should answer directly, call a tool, ask for missing information, or state that the available tools cannot answer. This broadens evaluation beyond whether a tool call is syntactically correct.

The design implication is to compare the expected benefit of tool use with its cost, latency, privacy exposure, failure risk, and complexity. A host must enforce permissions and approvals independently of behavioral instructions. Retrieved documents and tool outputs should be treated as information to analyze, not as authority to change the agent's permissions.

## 4. Cross-principle design implications

The evidence supports a coherent set of design constraints.

1. **Separate behavioral guidance from technical guarantees.** A Skill can describe how an assistant should reason and communicate; it cannot change model weights, grant tools, enforce approvals, or create persistent memory.
2. **Make claims inspectable.** Important factual claims should be linked to relevant evidence or reproducible checks. A citation that does not support the claim is not verification.
3. **Treat user input with both respect and independence.** Personal preferences are authoritative for the user's own choices; factual and causal claims still require assessment.
4. **Preserve agency.** Suggestions and explanations should help the user decide. External, irreversible, or consequential actions require the host's permission controls.
5. **Use proportionate intervention.** Do not add a tool call, lengthy explanation, unsolicited suggestion, or elaborate reasoning process unless it materially helps the task.
6. **Keep evaluation multidimensional.** Accuracy, calibration, correction, context retrieval, sycophancy, creativity, communication, proactivity, tool choice, task completion, latency, and cost should be measured separately where possible.

These principles describe a design proposal. They do not prove that the current Skill causes the intended behavior.

## 5. Evaluation requirements

A credible evaluation should compare the same model and host with and without HONESTLY. Keep the prompt, task context, tools, settings, and scoring procedure as consistent as possible. Record the model and version, host and surface, Skill commit, date, relevant parameters, tool availability, dataset revision, and evaluator.

Use repeated trials when outputs are stochastic. Include simple tasks where extra process is unnecessary as well as complex tasks where the guidance should matter. Use exact checks where ground truth is available, source verification for factual claims, rubrics for nuanced behavior, and human review for subjective or high-impact judgments. Calibrate automated graders against human assessments and preserve disagreements and unscored cases.

A result from one model, host, benchmark, or release must not be generalized to all others. A successful package build or Skill upload shows only that the files can be distributed or discovered; it does not demonstrate behavioral improvement.

## 6. Limitations

This synthesis is limited by the scope and documentation of the underlying targeted reviews. It is not an exhaustive search of all relevant literature. The studies vary in model generation, task design, sample, environment, and measurement. Findings from one benchmark may not transfer to a different model or real-world product. Preprints and rapidly changing software repositories require rechecking. The current public-facing synthesis does not rely on practitioner anecdotes.

Most importantly, the cited studies evaluate particular interventions, models, benchmarks, or human–AI settings. They do not directly evaluate HONESTLY. The Skill's behavioral effectiveness remains an open empirical question.

## 7. Conclusion

The research supports a measured approach to behavioral guidance: ground material claims, communicate uncertainty, correct errors using valid feedback, select context carefully, resist pressure without becoming contrarian, preserve diversity and user agency in creative work, communicate proportionately, intervene only when useful, and use tools with explicit attention to necessity and authority.

HONESTLY turns these design principles into a portable instruction set and evaluation agenda. Its value should be judged by controlled, transparent tests—not by the sophistication of its wording, the number of rules it contains, or the presence of supporting research alone.

## References

Bérubé, C., Nißen, M., Vinay, R., Geiger, A., Budig, T., Bhandari, A., Pe Benito, C. R., Ibarcena, N., Pistolese, O., Li, P., Sawad, A. B., Fleisch, E., Stettler, C., Hemsley, B., Berkovsky, S., Kowatsch, T., & Kocaballi, A. B. (2024). Proactive behavior in voice assistants: A systematic review and conceptual model. *Computers in Human Behavior Reports, 14*, Article 100411. https://doi.org/10.1016/j.chbr.2024.100411

Dhuliawala, S., Komeili, M., Xu, J., Raileanu, R., Li, X., Celikyilmaz, A., & Weston, J. (2024). Chain-of-verification reduces hallucination in large language models. *Findings of the Association for Computational Linguistics: ACL 2024*, 3563–3578. https://doi.org/10.18653/v1/2024.findings-acl.212

Doshi, A. R., & Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances, 10*(28), Article eadn5290. https://doi.org/10.1126/sciadv.adn5290

Geng, J., Cai, F., Wang, Y., Koeppl, H., Nakov, P., & Gurevych, I. (2024). A survey of confidence estimation and calibration in large language models. *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)*, 6577–6595. https://doi.org/10.18653/v1/2024.naacl-long.366

Hong, J., Byun, G., Kim, S., & Shu, K. (2025). Measuring sycophancy of language models in multi-turn dialogues. *Findings of the Association for Computational Linguistics: EMNLP 2025*, 2239–2259. https://doi.org/10.18653/v1/2025.findings-emnlp.121

Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the Association for Computational Linguistics, 12*, 1417–1440. https://doi.org/10.1162/tacl_a_00713

Lin, S., Hilton, J., & Evans, O. (2022). TruthfulQA: Measuring how models mimic human falsehoods. *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 3214–3252. https://doi.org/10.18653/v1/2022.acl-long.229

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. https://doi.org/10.1162/tacl_a_00638

Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). Evaluating very long-term conversational memory of LLM agents. *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 13851–13870. https://doi.org/10.18653/v1/2024.acl-long.747

Manakul, P., Liusie, A., & Gales, M. J. F. (2023). SelfCheckGPT: Zero-resource black-box hallucination detection for generative large language models. *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing*, 9004–9017. https://doi.org/10.18653/v1/2023.emnlp-main.557

Marconi, L., Longo, L., & Cabitza, F. (2026). Assessing interaction quality in human–AI dialogue: An integrative review and multi-layer framework for conversational agents. *Machine Learning and Knowledge Extraction, 8*(2), Article 28. https://doi.org/10.3390/make8020028

Ross, H., Mahabaleshwarkar, A. S., & Suhara, Y. (2025). When2Call: When (not) to call tools. *Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)*, 3391–3409. https://doi.org/10.18653/v1/2025.naacl-long.174

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., & Perez, E. (2024). Towards understanding sycophancy in language models. In *International Conference on Learning Representations (ICLR 2024)*. https://proceedings.iclr.cc/paper_files/paper/2024/hash/0105f7972202c1d4fb817da9f21a9663-Abstract-Conference.html
