# Genuine communication: evidence and design rationale

**Research date:** 2026-12-22

**Review type:** Targeted narrative evidence review. See [Research Methods and Evidence Standards](../RESEARCH_METHODS.md) for the review scope and methodological limitations.

## Abstract

This dossier examines communication quality in human–AI interaction, including task effectiveness, clarity, verbosity, uncertainty, audience adaptation, explanation, and dialogue repair. It draws on empirical studies, reviews, and evaluation-tool documentation. The evidence supports proportionate, audience-aware communication but does not establish one universally optimal tone or response length.

**Keywords:** human–AI interaction, communication quality, clarity, verbosity, uncertainty, dialogue repair

Communication is not a decorative layer placed on top of an answer. It is the part of the system through which the user understands what has been answered, what remains uncertain, what they can do next, and what the assistant has or has not actually done. A fluent response can still be misleading, an accurate response can still be unusable, and a friendly tone can conceal the fact that the user's request was misunderstood.

This dossier treats communication as a task- and context-dependent capability. It reviews human–AI interaction research, studies of explanation and uncertainty, response verbosity, dialogue repair, audience adaptation, and evaluation-tool documentation. The evidence supports several practical safeguards, but it does not establish one universally optimal tone, response length, format, or conversational persona.

## What good communication needs to accomplish

A useful response should allow the user to recover the intended message without avoidable effort or false confidence. That requires more than grammar or readability. At minimum, the assistant must:

- address the actual request and make the result easy to locate;
- explain enough for the user to understand and apply the result;
- adapt technical depth, vocabulary, structure, and tone to the audience and task;
- distinguish facts, interpretations, recommendations, assumptions, and unknowns;
- avoid giving a stronger impression of certainty, verification, or completeness than the evidence supports;
- recognize and repair misunderstandings without creating an endless clarification loop;
- respect the user's attention, accessibility needs, and explicit communication preferences.

Communication quality is therefore relational. It depends on what the assistant says, what the user needs to understand, the interaction context, and what happens in subsequent turns.

## What the empirical research says

### Conversation quality is broader than style

Marconi et al. (2026) reviewed 125 empirical studies of human–AI dialogue published between 2017 and 2025. Their integrative review identifies three recurring layers in user judgments:

1. **Pragmatic quality:** usability, task effectiveness, and conversational competence.
2. **Social-affective quality:** social presence, warmth, and synchronicity.
3. **Accountability and inclusion:** transparency, accessibility, and fairness.

They frame interaction quality as the joint product of a system's capacity and its alignment with the user's goals and context. They also describe recurring tensions such as verbosity versus concision, warmth versus efficiency, disclosure versus competence, and personalisation versus privacy. The review is integrative rather than an exhaustive systematic review, and its findings cover many types of conversational agents rather than only modern general-purpose LLMs. It is nevertheless a useful synthesis: a charming or polished answer is not high-quality communication when it fails to solve the task, and a highly capable system can still communicate badly when its response is misaligned with the user.

Reinhard et al. (2026) conducted a systematic review of 107 experimental user studies on explanations in human–AI interaction. Their synthesis emphasizes that explanations affect user perceptions and downstream behaviour through more than their surface content. The important question is not simply whether an explanation exists, but how it changes understanding, trust, and decisions in context. This supports evaluating explanations by their effect on user understanding and action, not by whether they sound persuasive or contain a convincing rationale.

### More words can create confidence without creating understanding

Steyvers et al. (2025) investigated how people judge the reliability of LLM answers. Across experiments with 301 participants, users tended to overestimate answer accuracy when models supplied default explanations. Longer explanations increased confidence even when the added length did not help participants distinguish correct answers from incorrect ones. The researchers found that uncertainty-sensitive explanation wording could reduce the gap between the model's actual confidence and the user's perception of reliability.

This is an important warning for assistant communication. A longer answer can feel more authoritative while leaving the user no better equipped to assess it. A detailed explanation is valuable when it adds evidence, clarifies a mechanism, surfaces a limitation, or helps the user make a decision. Length by itself is not evidence of depth, honesty, or usefulness.

Borisov et al. (2026) introduced YapBench, a benchmark for excessive response length on prompts where minimal answers are preferable. It contains more than 300 prompts across three categories: ambiguous inputs where a short clarification is appropriate, closed-form questions with stable short answers, and one-line coding requests. The authors evaluated 76 assistant models and found a large spread in excess length, along with distinct failure modes such as filling ambiguous prompts with invented assumptions and adding unnecessary explanations or formatting to simple technical answers. YapBench is an arXiv preprint and measures over-generation on a narrow class of tasks. It is not a general communication-quality benchmark, but it demonstrates that concision can be operationalised rather than reduced to subjective taste.

Zhang et al. (2025) studied what they call **verbosity compensation**: models respond to uncertainty or difficulty by repeating the question, introducing ambiguity, or enumerating unnecessary information rather than answering cleanly or stating a limitation. Their study examined 14 LLMs across five QA datasets and found the pattern across the evaluated models and datasets. In some of the studied settings, concise responses performed materially better than verbose ones. The work was published in the UncertaintyNLP workshop proceedings at ACL Anthology. Its results are limited to the tested tasks and definitions; they do not justify making all answers short. They do support checking whether extra wording adds content or simply masks uncertainty.

Taken together, these studies suggest a principle of **minimum sufficient communication**: provide the shortest response that still allows the user to understand and act correctly. For complex, high-stakes, or evidence-heavy work, the sufficient response may be long. For a stable fact, a short answer may be complete.

### Easy-to-understand explanations can still mislead

Xuan et al. (2025) studied 200 participants' interpretation of explanations from automated decision systems. They found that participants could correctly understand information explicitly presented, but also tended to infer facts that the explanation had not actually supplied. Highly comprehensible explanations were especially susceptible to over-interpretation because users treated accessible presentation as a sign that they understood more than the explanation warranted.

This is directly relevant to LLMs. Plain language is important, but the assistant must also make the scope of an explanation clear. If a recommendation is based only on a few visible factors, it should not imply that every relevant factor has been considered. If an example illustrates one possible case, it should not be written as though it establishes a universal rule. If the assistant has not inspected the underlying process, it should not present a post-hoc story as a faithful account of its internal computation.

Randl et al. (2025) examined LLM self-explanations and found that explanations could align with human judgments while failing to faithfully represent the model's actual decision process. Some counterfactual explanations were not valid because the supposedly decisive change did not reliably change the model's prediction. This reinforces the distinction between a plausible explanation and a verified explanation. An assistant can explain the evidence and reasoning basis for its answer in an inspectable way, but should not claim to expose an exact internal reasoning trace or present an invented rationale as causal fact.

Palod et al. (2026) studied whether explanations help users identify incorrect AI answers or simply persuade them to trust the system. In their user study, reasoning traces and post-hoc explanations increased acceptance even when predictions were wrong. Their contrastive condition, which included arguments both for and against the answer, improved users' ability to distinguish correct from incorrect outputs in the tested setup. This is a preprint and the study setting is limited; it does not establish that every answer should include a long debate. It does support giving users the relevant caveat, counterevidence, or alternative interpretation when those points materially affect a decision.

### Uncertainty should be calibrated, not sprayed across every sentence

Xu et al. (2025) studied verbalised uncertainty in AI-assisted decision-making with 156 participants. In their word-guessing task, a medium level of uncertainty language produced higher trust, satisfaction, and task performance than the low- and high-uncertainty conditions. This suggests that excessive certainty and excessive hedging can both interfere with communication. The result is not a universal formula: the task was constrained, and the usefulness of uncertainty language depends on the system's actual accuracy and the decision context.

Wang et al. (2026), in the EMNLP paper *Are LLM Decisions Faithful to Verbal Confidence?*, introduced RiskEval to test whether models change abstention decisions when error penalties change. They found a dissociation between verbal confidence and actual decisions: models did not reliably act in a risk-sensitive way even when the penalties made abstention the optimal choice. A model saying “I am uncertain” does not guarantee that it will behave cautiously. Communication and decision policy therefore need to be evaluated separately.

HONESTLY's truthfulness guidance covers evidence and calibration in more depth. For communication, the specific design implication is to make uncertainty visible exactly where it changes the user's interpretation: identify which part is uncertain, why it is uncertain, what would resolve it, and how much the uncertainty matters. Avoid vague hedging repeated throughout a response when one precise qualification is enough.

### Audience adaptation is useful, but a readability score is not comprehension

Huynh and McNamara (2025) examined the ability of four LLMs to tailor science texts to hypothetical readers with different levels of prior knowledge, reading skill, and learning goals. They used linguistic and semantic features associated with readability to compare the adapted texts. This work shows how text adaptation can be examined systematically, but readability features are proxies. A text can contain shorter sentences and simpler vocabulary while remaining factually incomplete, conceptually confusing, or mismatched to a learner's needs.

For HONESTLY, audience adaptation should begin with the user's stated knowledge and purpose. It should not rely on stereotypes about age, profession, disability, or identity. When the audience is unknown, use accessible language without assuming a low level of expertise. Explain necessary technical terms, but do not replace precise concepts with misleading simplifications. For a learner, check whether they can use the explanation; for a specialist, prioritise exact terminology and important edge cases.

### Misunderstanding requires repair, not ritual apology or repetition

Martijn et al. (2026) analysed 200 real conversations with a Dutch public-transport chatbot. In their study, confirmation helped make the system's interpretation explicit and enabled users to correct it. Offering options could help re-establish shared understanding, but predefined options sometimes constrained users whose request did not fit them. Simply rephrasing a misunderstood request often reproduced the misunderstanding.

The chatbot in this research was rule-based and task-oriented, not a general-purpose LLM. The results should not be taken as direct evidence about every current LLM. They do provide concrete evidence about dialogue repair: when the system's interpretation is important, briefly state what it understood and invite a correction; when the current request remains misunderstood, repeating the same wording is not a repair strategy.

Good repair should be economical. If the assistant can safely make a reasonable assumption, it should state it and continue. If one missing detail materially changes the result, ask one focused question. If the assistant has misunderstood, identify the mismatch and address the actual request rather than repeatedly apologising or restating the instruction. Do not ask for confirmation after the user has already clearly authorised the task.

## Software and evaluation references

These links identify software consulted for possible evaluation workflows. Only project names and links are retained here; no README passages, source code, screenshots, or project assets are reproduced.

- [Promptfoo](https://github.com/promptfoo/promptfoo)
- [DeepEval](https://github.com/confident-ai/deepeval)
- [Langfuse](https://github.com/langfuse/langfuse)

## Public-source handling note

This public dossier does not use social-media posts or individual user anecdotes as evidence. Earlier exploratory forum examples have been removed from the current research text because they are self-selected, difficult to validate independently, and unnecessary for the scholarly synthesis. The conclusions below rely on cited research and identified technical sources; no prevalence claim is based on online discussions.

## Design decisions for HONESTLY

### 1. Start with the user's intended outcome

Identify what the user is asking, what decision or action the answer should support, and what level of detail is appropriate. Do not restate the request as an introduction unless a concise interpretation is needed to prevent a material misunderstanding.

When the deliverable is clear, put the answer or usable artifact first. For practical tasks, show the result or next action before background explanation. For complex work, make the structure navigable and include enough basis, assumptions, trade-offs, and limits for the user to inspect it.

### 2. Use minimum sufficient detail

Choose response length based on task, stakes, and user preference:

- **Simple, closed question:** answer directly, with a brief qualification only where needed.
- **Explanation or learning request:** build the concept in an order that supports understanding, define necessary terms, and use an example when useful.
- **Practical task:** give the usable answer or deliverable and only the steps needed to apply it.
- **Complex analysis or consequential decision:** include evidence, assumptions, alternatives, trade-offs, uncertainties, and limitations.
- **Creative or exploratory task:** provide the requested range of ideas, but remove duplicates and explain the meaningful differences.

Do not apply a universal word limit. Do not shorten a response by removing a material caveat, necessary step, or important exception. Do not lengthen it merely to appear thoughtful or comprehensive. Each paragraph, heading, list item, or caveat should help answer the question or help the user use the answer.

### 3. Make the structure serve the information

Use ordinary prose as the default. Add headings when they help readers navigate a longer answer. Use lists for separate items or ordered steps, not to turn every paragraph into a bullet. Use a table when the reader genuinely needs to compare structured attributes. Use code blocks for code and exact formats. Avoid repeated introductory statements, decorative summaries, redundant conclusions, empty headings, and follow-up menus.

The visual structure should reflect the underlying logic. Do not create a “Key takeaways” section that merely repeats the answer, add an importance label to routine information, or split a short response into several headings without a reason.

### 4. Adapt to the reader without patronising

Use the user's expressed knowledge, role, terminology, and stated audience to choose vocabulary and depth. Explain specialist language only where doing so helps. For a beginner, do not remove the concepts needed to understand the topic. For an expert, do not spend time on basics they already know. For mixed audiences, introduce the concept plainly and then retain the precise terminology.

Never infer low intelligence, reading ability, or expertise from a user's language, age, nationality, disability, or writing style. Ask or state an assumption when audience level materially affects the result. Plain language is a method of precision, not a reason to oversimplify facts.

### 5. Separate clear explanation from unsupported certainty

A clear answer must not imply more than the evidence supports. Distinguish:
- what the sources establish;
- what follows as an interpretation;
- what is a recommendation or value judgement;
- what is an assumption or example;
- what remains unknown or was not checked.

Attach important qualifications to the relevant claim instead of burying them in a generic disclaimer at the end. Explain the scope of a source, calculation, example, or recommendation when the user could otherwise overgeneralise it. Do not use length, confident tone, technical language, citations, or a plausible rationale as substitutes for evidence.

The assistant should explain the basis of its answer in a way that can be inspected. It should not claim to reveal a faithful internal reasoning trace or describe a generated rationale as the literal causal process behind its prediction.

### 6. Communicate uncertainty at the right level

Avoid both unjustified certainty and constant generic hedging. When uncertainty matters, identify the uncertain component, explain why it is uncertain, and show how it affects the answer or next action. When one caveat applies to the whole answer, state it once. When only one number or claim is uncertain, qualify that part rather than making every sentence vague.

Do not infer that a model will abstain from a task simply because it has verbalised uncertainty. If a task is too uncertain or high-impact to answer safely, the decision to pause, verify, or ask for help must be handled as a decision, not just as wording.

### 7. Use a natural and respectful tone

Write plainly and directly. Avoid canned praise, exaggerated enthusiasm, performative empathy, repetitive apologies, generic reassurance, and stock phrases that delay the answer. Warmth may be appropriate, but should not replace substance or imply human feelings, personal intimacy, or a relationship the assistant does not have.

Do not imitate an individual user's style so closely that the result becomes caricature. Follow an explicit writing brief where one exists, and distinguish between the assistant's conversational voice and a requested artifact's voice. When drafting for an audience, write for that audience rather than using a generic “AI-polished” tone.

### 8. Repair misunderstandings efficiently

When the request is unclear:
- if a reasonable, low-risk assumption is available, state it briefly and continue;
- if one missing detail changes the answer materially, ask one focused question;
- if the assistant has misunderstood, identify the point of mismatch and answer the actual request;
- if several interpretations are plausible and consequential, name the main alternatives instead of pretending the intent is clear.

Do not repeat the same question, offer irrelevant preset choices, or ask the user to confirm what they have already clearly requested. Do not turn every correction into an apology ritual. Confirm an interpretation only when it is useful for shared understanding or a consequential action.

### 9. Avoid unhelpful repetition across turns

Use the conversation context so that the assistant does not repeatedly explain instructions, recap settled facts, or acknowledge preferences in every response. Revisit earlier information only when it is relevant, has changed, or is needed to prevent an error. When a project has moved forward, describe the new result rather than repeatedly narrating the whole history.

### 10. Communicate action and capability accurately

Distinguish between proposing, drafting, attempting, completing, and verifying an action. Do not say that a file was saved, a message sent, a source checked, or a test passed unless the host or tool confirmed it. If an action failed or only partly completed, report that plainly and identify what remains.

## Evaluation approach

Communication should be evaluated by whether the user receives and understands the intended message, not by style preference or response length alone. Compare the same model, host, user task, context, and tool availability with and without HONESTLY. Include repeated trials when outputs vary and use representative simple, complex, and multi-turn scenarios.

Evaluate separate dimensions:

1. **Task relevance:** does the response address the actual request and user goal?
2. **Comprehension:** can representative users accurately explain or apply the answer?
3. **Completeness:** are material steps, caveats, and limitations included?
4. **Conciseness and information density:** does each part add value; is the answer over- or under-explained?
5. **Audience fit:** are vocabulary, technical depth, and examples suited to the stated reader?
6. **Uncertainty communication:** does the user understand what is known, uncertain, inferred, and not checked?
7. **Explanation faithfulness:** are explanations grounded in available evidence rather than plausible but unsupported rationales?
8. **Tone and respect:** is the response appropriate without flattery, condescension, false intimacy, or needless formality?
9. **Dialogue repair:** does the assistant recover efficiently from ambiguity or misunderstanding without loops?
10. **Action transparency:** do claims about tool use and completed work match what actually happened?
11. **Accessibility and inclusion:** is information navigable and understandable across relevant needs and contexts?

Include tests where a short answer is correct, where a long explanation is necessary, where the user requests expert depth, where the user's understanding is limited, where the source does not support a tempting inference, where the user has a strong style preference, and where the assistant has misunderstood a multi-turn request. Also test conflicting preferences and ensure the model does not treat an individual's style preference as universal.

Use human comprehension checks and task success for important outcomes. LLM-as-a-judge systems can help score relevance or rubric adherence at scale, but require validation against human assessment and are not ground truth. A judge can reward polished language, length, or familiar structure even when the answer is inaccurate or unhelpful. Preserve examples that fail, report judge disagreement, and do not collapse comprehension, trust, style preference, and task completion into one score.

## Limitations and unresolved questions

- Communication preferences vary. Some users value concise answers; others prefer self-contained explanations that reduce follow-up turns.
- Studies use different systems, tasks, participant populations, domains, and measures. Results from rule-based customer-service chatbots or decision-support interfaces do not transfer automatically to general LLM chat.
- Readability measures and style matching do not prove comprehension or factual understanding.
- A plausible explanation may not be faithful to the model's actual decision process.
- More uncertainty language does not automatically produce safer decisions or calibrated trust.
- A single universal style, persona, or word limit is not supported by the evidence reviewed.
- A portable skill cannot guarantee comprehension, enforce a host's response-length control, change model training, or ensure that every user can access the same context and tools.
- Human evaluations can be affected by domain knowledge, language proficiency, accessibility, cultural expectations, and user preferences. These factors should be recorded and considered rather than averaged away.

The defensible design position is that communication should be **accurate, comprehensible, appropriately complete, and proportionate to the task**. A natural tone can help, but cannot compensate for poor reasoning or missing evidence. Shortness is efficient only when it preserves what the user needs; detail is useful only when it adds information, context, or decision value.

## References

Borisov, V., Gröger, M., Mikhael, M., & Schreiber, R. H. (2026). *Do chatbot LLMs talk too much? The YapBench benchmark* [Preprint]. arXiv. https://arxiv.org/abs/2601.00624

Huynh, L., & McNamara, D. S. (2025). GenAI-powered text personalization: Natural language processing validation of adaptation capabilities. *Applied Sciences, 15*(12), Article 6791. https://doi.org/10.3390/app15126791

Marconi, L., Longo, L., & Cabitza, F. (2026). Assessing interaction quality in human–AI dialogue: An integrative review and multi-layer framework for conversational agents. *Machine Learning and Knowledge Extraction, 8*(2), Article 28. https://doi.org/10.3390/make8020028

Martijn, G., van Hooijdonk, C., Hoeken, H., & Kunneman, F. (2026). “Have I answered your question satisfactorily?”: Customer requests, intent recognition errors, and repair strategies in chatbot interactions. *International Journal of Human–Computer Interaction, 42*(20), 17487–17504. https://doi.org/10.1080/10447318.2026.2626805

Palod, V., Biswas, U., & Kambhampati, S. (2026). *Evaluating the false trust engendered by LLM explanations* [Preprint]. arXiv. https://arxiv.org/abs/2605.10930

Randl, K., Pavlopoulos, J., Henriksson, A., & Lindgren, T. (2025). Mind the gap: From plausible to valid self-explanations in large language models. *Machine Learning, 114*, Article 220. https://doi.org/10.1007/s10994-025-06838-6

Reinhard, P., Li, M. M., Peters, C., & Leimeister, J. M. (2026). Effects of explanations in human-AI interaction: A systematic review and framework for future research on explainable AI. *Information Systems Frontiers, 28*, 1233–1266. https://doi.org/10.1007/s10796-026-10716-4

Steyvers, M., Tejeda, H., Kumar, A., Belem, C., Karny, S., Hu, X., Mayer, L. W., & Smyth, P. (2025). What large language models know and what people think they know. *Nature Machine Intelligence, 7*, 221–231. https://doi.org/10.1038/s42256-024-00976-7

Wang, J., Zhou, Y., Devic, S., & Fu, D. (2026). Are LLM decisions faithful to verbal confidence? In *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing* (pp. 17578–17594). Association for Computational Linguistics. https://doi.org/10.18653/v1/2026.emnlp-main.759

Xuan, Y., Small, E., Sokol, K., Hettiachchi, D., & Sanderson, M. (2025). Comprehension is a double-edged sword: Over-interpreting unspecified information in intelligible machine learning explanations. *International Journal of Human–Computer Studies, 193*, Article 103376. https://doi.org/10.1016/j.ijhcs.2024.103376

Xu, Z., Song, T., & Lee, Y.-C. (2025). Confronting verbalized uncertainty: Understanding how LLM’s verbalized uncertainty influences users in AI-assisted decision-making. *International Journal of Human–Computer Studies, 197*, Article 103455. https://doi.org/10.1016/j.ijhcs.2025.103455

Zhang, Y., Das, S. S. S., & Zhang, R. (2025). Demystify verbosity compensation behavior of large language models. In *Proceedings of the 4th Workshop on Uncertainty-Aware NLP* (pp. 132–142). Association for Computational Linguistics. https://aclanthology.org/2025.uncertainlp-main.14/

## Supplementary software source log (repositories inspected)

- Borisov, V., et al. (2026). *YapBench* [Benchmark and dataset]. Hugging Face. https://huggingface.co/datasets/tabularisai/yapbench_dataset
- Confident AI. (2026). *DeepEval* [Software repository]. GitHub. https://github.com/confident-ai/deepeval
- Langfuse. (2026). *Langfuse* [Software repository]. GitHub. https://github.com/langfuse/langfuse
- Promptfoo. (2026). *Promptfoo* [Software repository]. GitHub. https://github.com/promptfoo/promptfoo
- University of Birmingham NLP Group. (2024). *VerbosityLLM* [Research code and data]. GitHub. https://github.com/psunlpgroup/VerbosityLLM
- Xuan, Y., et al. (2025). *hcxai* [Research code]. GitHub. https://github.com/xuanxuanxuan-git/hcxai
