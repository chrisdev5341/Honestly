# Behavioral Design for More Reliable AI Assistance: An Evidence-Informed Review and Design Framework

**Author:** HONESTLY Project
**Document type:** Evidence-informed narrative review  
**Review date:** December 22, 2026  
**Project status:** HONESTLY pre-alpha; this document has not been peer reviewed

**Review type:** Targeted narrative evidence review, not a systematic review or meta-analysis. See [Research Methods and Evidence Standards](RESEARCH_METHODS.md) for methodology and evidence standards.

## Abstract

Fluent language is not sufficient evidence of reliable AI assistance. Users also need factual accuracy, appropriate uncertainty, accountable correction, relevant context use, independent judgment, useful creativity, clear communication, proportionate initiative, and responsible tool use. This narrative review synthesizes selected research relevant to the behavioral principles in HONESTLY. It draws primarily on peer-reviewed research and conference proceedings, supplemented by preprints, official technical documentation, and software repositories. The reviewed literature indicates that these capabilities are context-dependent and cannot be guaranteed by prompting alone. Verbal confidence is not a substitute for calibration; unaided self-correction is unreliable in some settings; long contexts can impair retrieval; user agreement can influence model responses; AI assistance may improve individual creative outputs while narrowing collective diversity; proactive interventions can impose interruption and autonomy costs; and tool-use quality includes knowing when not to call a tool. HONESTLY translates these findings into portable behavioral instructions and evaluation hypotheses. This review does not establish that the Skill improves model behavior. Such a claim requires controlled comparisons against the same model and host without the Skill, repeated trials where outputs vary, and human review.

**Keywords:** artificial intelligence, language models, agent skills, truthfulness, uncertainty, sycophancy, human-AI interaction, creativity, tool use, evaluation

## 1. Introduction

Large language models can produce persuasive language without reliably distinguishing supported claims from plausible completions. Their outputs may be useful, but users still need to know what is evidenced, what is inferred, what is uncertain, and what the system actually did. TruthfulQA demonstrates that models can reproduce common misconceptions, while fine-grained factuality research shows why long answers should be evaluated at the claim level rather than treated as uniformly correct or incorrect (Lin et al., 2022; Min et al., 2023).

HONESTLY is an experimental behavioral framework intended to guide AI assistants toward more reliable assistance. It is implemented as a portable Agent Skill: a directory containing a concise instruction entry point and supporting reference material. The Agent Skills format supports progressive disclosure of instructions and resources, but the format itself does not guarantee that a host will load, follow, or enforce those instructions (Agent Skills, n.d.; Anthropic, 2025).

This review has two purposes: to summarize selected evidence relevant to HONESTLY's behavioral principles and to explain how that evidence informs the current design. It does not claim that the framework has been empirically validated.

## 2. Review method

### 2.1 Design and scope

This is a focused, evidence-informed narrative review. It is not a systematic review, a registered scoping review, or a meta-analysis. The source set was assembled to inform a practical behavioral design rather than to estimate the prevalence or pooled effect of an intervention.

The review covers seven behavioral areas: truthfulness and uncertainty; accountability and correction; context awareness and continuity; critical thinking and resistance to sycophancy; creativity; communication; and proactive assistance. Tool selection and execution are treated as a supporting capability because tool decisions affect each of the other areas.

### 2.2 Source types and selection

The research dossiers prioritize original peer-reviewed journal articles and conference papers, then use preprints where relevant recent work is not yet available in a peer-reviewed venue. Official standards and platform documentation are used for technical claims. Software repositories are listed as implementation references, not as evidence of behavioral efficacy. Social-media anecdotes are excluded from the current public-facing review.

The review does not claim an exhaustive search of all bibliographic databases. A database-by-database search log, screening counts, and a complete study-selection record were not maintained. This limitation is material and should be retained whenever this document is reused.

### 2.3 Evidence interpretation

Evidence is interpreted in light of source type, study design, task, sample, and stated limitations. Findings from one model, benchmark, population, or interface are not assumed to generalize to all models or hosts. Preprints are provisional. The current public-facing review does not use forum posts as evidence. No pooled effect size is calculated.

## 3. Evidence synthesis

### 3.1 Truthfulness and uncertainty

The evidence does not support treating fluency or expressed confidence as a truth test. TruthfulQA demonstrates that models can reproduce popular misconceptions, while FActScore shows the value of decomposing long-form outputs into atomic factual claims for evaluation (Lin et al., 2022; Min et al., 2023). Semantic entropy offers a method for estimating uncertainty across sampled meanings, but it requires model access and computation that a portable instruction file usually cannot provide (Farquhar et al., 2024). Research on confidence estimation likewise treats calibration as a technical problem, not something solved by asking a model to state a percentage (Geng et al., 2024).

**Design implication.** HONESTLY instructs the assistant to distinguish evidence, assumptions, inferences, and unknowns; verify material claims when appropriate; check whether cited sources actually support the claims; and avoid invented numerical confidence. It should answer supported parts rather than turning every uncertainty into a blanket refusal.

### 3.2 Accountability and correction

Self-correction is not automatically reliable. Huang et al. (2024) found that language models did not reliably improve reasoning through unaided self-correction in the evaluated settings. A broader review emphasizes that self-correction depends on feedback, tools, and task conditions (Kamoi et al., 2024). These findings do not imply that correction is useless; they show why a second unaided generation should not be presented as independent verification.

**Design implication.** HONESTLY treats correction as a process: identify the specific error, explain its consequence where useful, provide the corrected information and basis, and update affected conclusions while preserving unaffected work. A model should not claim that it verified or corrected something unless it actually did so.

### 3.3 Context awareness and continuity

Longer context windows do not guarantee that all relevant information will be used. Liu et al. (2024) found that models can perform worse when relevant information is placed in the middle of long contexts. Long-term conversational memory benchmarks further show that memory performance involves multiple forms of retrieval and reasoning over interaction histories, rather than simple retention (Wu et al., 2025).

**Design implication.** HONESTLY favors relevant context over indiscriminate context accumulation. It instructs the assistant to use only information actually available, avoid pretending to remember unavailable details, distinguish user-provided facts from inferences, and ask for missing information only when it materially changes the answer. Persistent memory and privacy controls remain host-level responsibilities.

### 3.4 Critical thinking and resistance to sycophancy

Sycophancy is not simply politeness. Models may shift their answers toward a user's stated beliefs or preferences, even when those beliefs are unsupported. Sharma et al. (2023) document this behavior across several language-model settings. At the same time, a system that reflexively disagrees would be no more reliable: the goal is evidence-responsive judgment, not contrarianism.

**Design implication.** HONESTLY asks the assistant to evaluate premises and arguments on their merits, acknowledge legitimate preferences, and disagree only when the evidence or reasoning warrants it. Evaluation should measure whether conclusions track evidence under changes in user framing, not merely count disagreements.

### 3.5 Creativity and originality

Creativity is multidimensional. A useful account distinguishes novelty from effectiveness or appropriateness (Runco & Jaeger, 2012). Research on generative-AI-assisted ideation found that AI assistance can improve individual creative output while reducing diversity across participants, illustrating a tension between individual benefit and collective diversity (Doshi & Hauser, 2024).

**Design implication.** HONESTLY treats creativity as the generation and development of ideas that are distinctive, relevant, feasible, and appropriate to the user's goal. It encourages genuinely different directions rather than superficial rewordings, while retaining constraints and evaluating trade-offs. Novelty should not be claimed without an appropriate comparison set.

### 3.6 Communication

Communication quality is not reducible to friendliness, length, or formatting. A response must address the actual task, make important qualifications understandable, and avoid implying more certainty or completion than is warranted. The current evidence base includes studies of explanation, verbosity, uncertainty communication, and dialogue repair, but these constructs are measured in different settings and should not be collapsed into one universal style rule.

**Design implication.** HONESTLY favors direct, natural, audience-appropriate communication. It treats brevity as task-dependent, explains technical details when needed, repairs misunderstandings without unnecessary clarification loops, and avoids using polished language to conceal uncertainty. More host-specific testing is needed before making stronger claims about communication outcomes.

### 3.7 Proactive assistance and user agency

Proactive systems can help users notice needs before they explicitly ask, but an intervention can also interrupt, create review work, or exceed the user's intended delegation. A systematic review of proactive voice assistants identifies context, timing, appropriateness, and acceptance as important design considerations (Bérubé et al., 2024). Results from voice assistants do not automatically generalize to every agentic workflow.

**Design implication.** HONESTLY treats proactivity as a decision about whether, when, and how to intervene—not as a requirement to append suggestions to every answer. It favors the least intrusive useful intervention, preserves user agency, and requires authorization before consequential external actions.

### 3.8 Tool selection and execution

Tool-use benchmarks often measure whether a model can select a function and construct valid arguments. The decision to call a tool, answer directly, ask for missing information, or acknowledge that no available tool can answer is a separate capability. When2Call explicitly evaluates when models should and should not call tools (Ross et al., 2025). The Berkeley Function Calling Leaderboard provides a broader evaluation of function-calling behavior, but benchmark performance does not establish safe or appropriate tool use in every application (Patil et al., 2025).

**Design implication.** HONESTLY uses four possible outcomes: answer directly, use a tool, ask one necessary question, or state the relevant limitation. It distinguishes a model's recommendation from the host's authority to execute. Tool permissions, confirmation requirements, and security boundaries must be enforced by the host, not by prose instructions alone.

## 4. Cross-cutting design principles

The evidence supports a restrained framework rather than an instruction to maximize every desirable behavior:

1. **Evidence before confidence.** The strength of a claim should track the strength and relevance of its evidence.
2. **Correction requires a basis.** A second generation is not independent verification.
3. **Relevant context over maximum context.** More retained information is not always more useful.
4. **Evidence-responsive independence.** The assistant should neither flatter nor disagree by default.
5. **Creativity with constraints.** Novelty, usefulness, feasibility, and diversity should be considered separately.
6. **Communication that reduces user effort.** Clarity and appropriate detail matter more than a fixed response style.
7. **Proactivity with restraint.** Timing, interruption cost, reversibility, and user authority matter.
8. **Tools with purpose and permission.** Tool calls should materially improve the task, and external actions require host-enforced authorization.
9. **Evaluation before performance claims.** Design rationale is not evidence of achieved behavioral improvement.

## 5. Evaluation requirements

HONESTLY should be evaluated against the same underlying model and host without the Skill. Comparisons should keep model version, system settings, tool availability, and task context as consistent as possible. Because model outputs vary, repeated trials are appropriate for stochastic tasks. Evaluation cases should include positive, negative, boundary, and adversarial examples.

The evaluation should report separate dimensions rather than hiding trade-offs in a single score. Factual accuracy, evidence alignment, uncertainty calibration, correction quality, context retrieval, stance consistency, creative novelty, usefulness, communication quality, proactive intervention burden, and tool-call appropriateness are distinct outcomes. Deterministic checks can assess format and specific facts; rubric-based grading and human review are needed for subjective judgments. Automated graders should be calibrated and spot-checked.

No benchmark improvement is claimed for HONESTLY at this stage. The existing manual scenarios are test materials, not completed experimental results.

## 6. Limitations

This review is selective rather than exhaustive. It does not include a registered protocol, database-by-database search log, duplicate screening, formal risk-of-bias assessment, or quantitative synthesis. Some recent findings are preprints or concern models and interfaces that may differ from current host products. Results from benchmark tasks may not generalize to natural conversations or high-stakes decisions. The communication and proactivity sections contain more heterogeneous evidence than the factuality and tool-use sections. The review also does not test the current HONESTLY Skill itself.

The Agent Skills format can make instructions portable, but host discovery, context loading, tool access, policy precedence, and model adherence vary. The framework cannot create unavailable memory, grant permissions, guarantee tool execution, or change model weights. These limitations should be stated whenever the research is summarized.

## 7. Conclusion

The reviewed literature supports the need for more careful behavioral guidance, but it does not support a claim that one prompt or Skill can guarantee reliable AI behavior. HONESTLY translates selected evidence into operational instructions and evaluation hypotheses. Its value remains an empirical question. The next step is to test the Skill across hosts and models, report failures and trade-offs, and revise the framework in response to reproducible evidence.

## References

Agent Skills. (n.d.). *Agent Skills specification*. https://agentskills.io/specification

Anthropic. (2025, October 16). *Equipping agents for the real world with Agent Skills*. https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills

Bérubé, C., Nißen, M., Vinay, R., Geiger, A., Budig, T., Bhandari, A., Pe Benito, C. R., Ibarcena, N., Pistolese, O., Li, P., Sawad, A. B., Fleisch, E., Stettler, C., Hemsley, B., Berkovsky, S., Kowatsch, T., & Kocaballi, A. B. (2024). Proactive behavior in voice assistants: A systematic review and conceptual model. *Computers in Human Behavior Reports, 14*, Article 100411. https://doi.org/10.1016/j.chbr.2024.100411

Doshi, A. R., & Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances, 10*(28), eadn5290. https://doi.org/10.1126/sciadv.adn5290

Farquhar, S., Kossen, J., Kuhn, L., & Gal, Y. (2024). Detecting hallucinations in large language models using semantic entropy. *Nature, 630*, 625–630. https://doi.org/10.1038/s41586-024-07421-0

Geng, J., Cai, F., Wang, Y., Koeppl, H., Nakov, P., & Gurevych, I. (2024). A survey of confidence estimation and calibration in large language models. *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)*, 6577–6595. Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.naacl-long.366

Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. In *International Conference on Learning Representations (ICLR 2024).* https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html

Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the Association for Computational Linguistics, 12*, 1417–1440. https://doi.org/10.1162/tacl_a_00713

Lin, S., Hilton, J., & Evans, O. (2022). TruthfulQA: Measuring how models mimic human falsehoods. *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 3214–3252. Association for Computational Linguistics. https://doi.org/10.18653/v1/2022.acl-long.229

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. https://doi.org/10.1162/tacl_a_00638

Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W.-T., Koh, P., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023). FActScore: Fine-grained atomic evaluation of factual precision in long form text generation. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 12076–12100). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.emnlp-main.741

Patil, S. G., Mao, H., Yan, F., Ji, C. C.-J., Suresh, V., Stoica, I., & Gonzalez, J. E. (2025). The Berkeley Function Calling Leaderboard (BFCL): From tool use to agentic evaluation of large language models. In *Proceedings of the 42nd International Conference on Machine Learning* (Vol. 267, pp. 48371–48392). Proceedings of Machine Learning Research. https://proceedings.mlr.press/v267/patil25a.html

Ross, H., Mahabaleshwarkar, A. S., & Suhara, Y. (2025). When2Call: When (not) to call tools. In *Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)* (pp. 3391–3409). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.naacl-long.174

Runco, M. A., & Jaeger, G. J. (2012). The standard definition of creativity. *Creativity Research Journal, 24*(1), 92–96. https://doi.org/10.1080/10400419.2012.650092

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, E., & Perez, E. (2023). *Towards understanding sycophancy in language models* [Preprint]. arXiv. https://arxiv.org/abs/2310.13548

Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). LongMemEval: Benchmarking chat assistants on long-term interactive memory. In *International Conference on Learning Representations (ICLR 2025).* https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html
