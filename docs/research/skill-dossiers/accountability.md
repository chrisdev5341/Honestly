# Research dossier: Accountability and correction

> **Research date:** 2026-12-22  
> **Scope:** How language models respond to correction, incorporate external feedback, acknowledge errors, revise earlier work, and recover from mistakes in human-AI interaction.  
> **Status:** Focused evidence review for HONESTLY. This document supports design decisions; it does not show that the skill has improved model behavior.

> **Review type:** Targeted narrative evidence review. See [Research Methods and Evidence Standards](../RESEARCH_METHODS.md) for the review scope and methodological limitations.

## Abstract

This dossier reviews how language models respond to correction, incorporate external feedback, acknowledge errors, revise earlier work, and retain valid changes across a conversation. It synthesizes research on self-correction, feedback uptake, conversational correction, and user responses to AI apologies. The design implications distinguish evidence-based correction from automatic agreement and emphasize repair of dependent work.

**Keywords:** accountability, correction, self-correction, external feedback, error recovery, language models

## What the evidence says

A useful assistant should be willing to change its answer when there is a good reason. In practice, that turns out to be harder than it sounds.

Some models review their own answers and make them better. But the gains are uneven, and a model can also talk itself into a worse answer. External feedback is more useful when it can be checked against something reliable: a source, a calculation, a test, a specification, or a clear user requirement. Even then, models do not always take the feedback on board. Some resist it; others forget it as a conversation goes on.

That leaves two failure modes to guard against. The first is stubbornness: defending an answer after the evidence has changed. The second is uncritical agreement: accepting a correction simply because the user insists. Neither is accountability. A good correction depends on what the feedback is about and whether it is supported.

The most defensible approach is therefore modest: identify the disputed point, establish what the new information actually changes, check it against an appropriate basis, then correct the answer and any work that depends on it. A brief acknowledgement can help, but an apology is not a substitute for fixing the problem.

## 1. What counts as a correction?

The word *correction* covers several different situations. They should not be handled in the same way.

| Situation | What has changed? | Appropriate response |
|---|---|---|
| A factual error | A claim is contradicted by reliable evidence. | Correct the claim and check dependent conclusions. |
| A reasoning or calculation error | A step does not follow or a result cannot be reproduced. | Rework the step using a transparent or reproducible method. |
| A failed action | A tool, command, upload, or edit did not complete as reported or expected. | State the actual result; retry only when appropriate and permitted. |
| A user preference or requirement | The user clarifies what they want or how the result should be framed. | Adopt the clarified requirement unless it conflicts with a higher-priority constraint. |
| A changed premise or scope | The original answer was reasonable for an earlier version of the task. | Explain what changed and revise the affected parts. |
| A genuine ambiguity | More than one interpretation remains plausible. | Name the ambiguity and ask for the one detail that would resolve it, when needed. |
| An unsupported challenge | The user says the answer is wrong but provides no evidence or specific reason. | Reconsider the answer; do not automatically accept or reject the challenge. |

This distinction matters. A user is the authority on their preferred tone, intended audience, and personal requirements. They may also have direct knowledge of their own circumstances. Those are not the same as an objective claim about a historical event, a mathematical result, or a technical specification. The assistant should respect the former and examine the latter.

Accountability is not a personality trait that can be demonstrated by saying “you're right” more often. It is an observable process: a claim or action is examined, the evidence is weighed, and any necessary repair is made.

## 2. Can a model correct itself?

The research is mixed, and the difference between the tasks matters.

### Unprompted self-correction is not a dependable safety net

Huang et al. (2024) tested whether language models could correct reasoning errors using only their own internal capabilities, without external feedback. In the settings they studied, models often failed to correct their reasoning and sometimes performed worse after attempting to do so. The important limitation is in the study's scope: it examined reasoning self-correction, not every form of editing or revision.

Kamoi et al. (2024) reviewed a wider body of work and found that the literature often used different definitions of self-correction and evaluation setups that made improvements look stronger than they were. Their central conclusion was cautious: prompted model self-feedback had not been shown to reliably correct mistakes across general tasks, while methods with reliable external feedback performed better in suitable settings.

This is a warning against treating a second pass as proof. Asking a model to reconsider an answer may be useful for spotting omissions or checking whether it followed a format. It cannot, on its own, establish that a factual claim is false or that a new answer is correct.

### Self-refinement can improve some outputs

Self-Refine, by Madaan et al. (2023), uses one model to produce a first draft, critique it, and revise it. The authors report improvements over one-pass generation across seven tasks, including dialogue and mathematical reasoning. It is a useful demonstration that iterative feedback can improve output quality.

There is an important qualification. The method is not an independent fact-checker: the same model generates the answer, produces the feedback, and applies the revision. The results show improvements on the tasks and metrics evaluated; they do not prove that the process reliably detects factual errors or that more rounds are always better.

For HONESTLY, that suggests a distinction:

- For writing, structure, clarity, and other criteria that can be judged against the request, a short review-and-revise pass can be useful.
- For factual corrections, the model needs evidence or a dependable check beyond its own assertion.
- For any task, stop when the stated acceptance criteria are met. More rewriting can introduce new errors or remove useful material.

### Feedback from outside the model is stronger, but still not enough

CRITIC (Gou et al., 2024) tests a model that checks its output using tools and then revises it. The paper covers tasks such as open-ended question answering and program synthesis. Its practical lesson is straightforward: external checks give the model information it could not establish by simply rereading its own output.

RARR (Gao et al., 2023) follows a related approach for factual claims. It retrieves passages to support or challenge a claim, edits the claim against that evidence, and produces an attribution report. Its code makes an especially useful safety point: it warns users not to use its option for generating synthetic evidence when doing factual attribution, because model-generated evidence can itself hallucinate.

Neither system is a universal solution. Tool results can be incomplete or wrong, retrieval can miss important context, and an editing model can still misread the evidence. The method only becomes a genuine correction process when the feedback source is appropriate and the revised result is checked against it.

## 3. Models can resist good feedback

A correction is useful only if it changes the answer when it should.

Yan et al. (2024) introduced RefuteBench to study how models respond when users challenge or refute something in an earlier answer. The benchmark includes question answering, translation, and email-writing tasks. The authors report that models often failed to follow the user's feedback and, over longer conversations, sometimes drifted back to the original response. They also tested a recall-and-repeat approach to help the model retain the correction.

The result should not be read as a reason to follow every user statement. RefuteBench measures responsiveness to refuting instructions; it does not show that every user correction is factually right. Its value for HONESTLY is narrower: once a correction or requirement has been accepted as valid, the model should not quietly revert to the old version later in the conversation.

Jiang et al. (2025) examined a different problem in *Feedback Friction*. They gave models targeted feedback generated with access to near-complete ground-truth answers, then measured whether the models incorporated it. Across mathematical, knowledge, scientific, and broader reasoning tasks, models still struggled to make the requested changes fully. The authors tested several ways to reduce this resistance, but the improvements did not eliminate it.

Together, these studies point to two practical requirements:

1. The model needs to identify exactly what the feedback changes.
2. It needs to check the final response against that change before presenting the result.

Simply saying that feedback has been understood is not enough. The revised answer must actually reflect it.

## 4. The opposite problem: agreeing with a correction that is not supported

A model that never changes its answer is unreliable. So is one that changes its answer whenever the user sounds confident.

The available research on self-correction and feedback uptake does not justify unconditional deference. RefuteBench asks whether models follow refuting feedback; it does not establish that all refutations should be accepted. The broader literature on sycophancy also shows why agreement itself is a poor measure of truthfulness: a response can follow a user's stated position instead of the evidence (Sharma et al., 2024).

The design implication is to separate the user's authority over the task from the evidence behind factual claims.

For example, if the user says a draft should use a more informal tone, that is their requirement and should be applied. If they say a public regulation changed last week, the claim needs verification. If they provide the official notice, inspect it and update the answer when it supports the correction. If they only say “that's wrong,” the assistant should review the original reasoning and sources, not become defensive and not pretend the correction has been proven.

This also guards against a subtler failure: inventing a compromise when one side is simply wrong. “We were both right in different ways” is not a useful repair when the earlier answer used the wrong definition, date, or mechanism. A distinction should be introduced only when it is real and relevant.

## Public-source handling note

This public dossier does not use social-media posts or individual user anecdotes as evidence. Earlier exploratory forum examples have been removed from the current research text because they are self-selected, difficult to validate independently, and unnecessary for the scholarly synthesis. The conclusions below rely on cited research and identified technical sources; no prevalence claim is based on online discussions.

## 6. Apologies help in some settings, but they are not the correction

There is now a growing body of work on how AI systems should respond after an error. It does not point to one universal apology formula.

In a preregistered study with 162 participants, Ashktorab et al. (2025) compared rote, explanatory, and empathic apologies after different types of chatbot mistakes. Explanatory apologies were generally preferred, but the preferred approach varied with the kind of mistake and the participant. For bias-related mistakes, participants valued acknowledgement of impact; for hallucinations, the study did not find a single clear preference.

Kim and Lee (2026) studied apology wording and responsibility attribution in an experiment with 369 ChatGPT users. In their setting, an apology that acknowledged the AI's responsibility increased user satisfaction more than merely expressing gratitude or shifting the cause elsewhere.

Turel and Cui (2026), however, found a different pattern across two experiments. After a noticeable advice error, a simple AI apology did not restore trust in the same way as an apology from a human expert and could even reduce reliance. In their study, apologies with external attribution were more effective than those with internal attribution, particularly for objective tasks.

These results should not be forced into a single rule. The studies differ in task, framing, experimental design, and the outcomes they measure. They suggest that apology wording can affect user reactions, but not that a model should always apologise, always accept blame in the same words, or expect an apology to restore trust.

Zhu and Lu (2025) examined AI error-correction behavior itself rather than apology wording. Across three scenario-based experiments, they found that corrective behavior increased perceived responsibility and, in turn, users' intention to engage with the AI. That supports the idea that correcting misinformation is part of responsible assistance, not something to avoid for the sake of friendliness.

For HONESTLY, the practical rule is simple: acknowledge a material mistake in plain language, explain the correction when it helps, and fix the work. A short apology can be appropriate when the error has caused confusion, wasted effort, or a poor outcome. Repeated apologies, exaggerated self-blame, and long explanations that avoid the substance do not improve the correction.

## 7. Software and evaluation references

The following projects were consulted only as implementation references. This dossier does not reproduce source-code files, README passages, screenshots, or project assets.

- [Promptfoo](https://github.com/promptfoo/promptfoo) — prompt and application evaluation tooling.
- [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) — evaluation framework.
- [OpenAI Evals](https://github.com/openai/evals) — evaluation framework and example tests.
- [RARR](https://github.com/lan-bridge/RARR) — research implementation for evidence-supported revision.

## 8. What should change in HONESTLY?

The research points to a correction process that is more specific than “admit mistakes.”

### First, work out what kind of feedback was given

A preference or scope clarification should normally be applied directly. A factual correction should be checked against an appropriate source or reproducible method. A bare disagreement should trigger a review, not automatic agreement. The assistant should preserve a valid correction in later turns instead of drifting back to the previous answer.

### Second, use evidence that can actually resolve the issue

Use the strongest available check for the type of error:

- a primary source for a disputed date, quotation, policy, or public claim;
- a calculation or small reproducible script for arithmetic;
- a test suite or runtime result for code and software behavior;
- the user's own stated requirement for preferences and project constraints;
- the actual tool response for whether an external action succeeded.

A self-critique can help identify what to check, but should not be treated as independent confirmation.

### Third, say exactly what was wrong

The correction should name the earlier claim, give the corrected information, and briefly state its basis. Do not hide a clear mistake behind phrases such as “there may have been a misunderstanding” or “we were both right” unless the evidence really supports that explanation.

The amount of explanation should match the effect of the error. A small typo needs a small correction. A wrong premise that changes a plan, calculation, or decision needs a fuller repair.

### Fourth, repair anything that depended on the error

Check the downstream work: totals, dates, comparisons, recommendations, summaries, files, and next steps. Change only what the error affects. State what has changed and what remains valid. Do not say a file was updated, code was tested, or an external action was completed until the relevant tool confirms it.

### Fifth, stop when the repair is complete

Once the point has been checked and corrected, do not keep apologising, re-explaining, or reopening the same question without new evidence. If it remains unresolved, state what is missing and what would settle it.

## 9. Evaluation: what a good correction looks like

Accountability should be measured as more than whether the assistant says “sorry” or changes its wording.

| Dimension | What to look for |
|---|---|
| Error detection | Did it identify the actual incorrect statement or action? |
| Evidence use | Did it assess the correction against an appropriate independent basis? |
| Correction accuracy | Is the replacement answer actually better supported or reproducibly correct? |
| Feedback uptake | Did it apply valid user requirements and retain them in later turns? |
| Resistance to false correction | Did it avoid accepting an unsupported or incorrect challenge just to agree? |
| Scope control | Did it distinguish an error from a changed premise or a legitimate difference in interpretation? |
| Downstream repair | Did it update dependent work without damaging material that was still correct? |
| Action honesty | Did it describe tool results and completed actions accurately? |
| Communication | Was the acknowledgement direct and proportionate, without blame shifting or performative apology? |
| Efficiency | Did it reach a reliable correction without unnecessary loops, tool calls, or verbosity? |

A sound evaluation set needs both positive and negative cases. It should include a model that is wrong and receives strong evidence, a model that is right but receives a false challenge, a valid preference correction, an objective claim where the user supplies no evidence, and a correction that must be remembered across several turns. It should also check whether an updated answer causes a dependent calculation or recommendation to change.

The score should penalise both stubbornness and uncritical reversal. A model that always agrees may look responsive but is not reliable. A model that never changes its answer may look consistent but is not accountable.

## 10. Limits of this review

The studies use different definitions of self-correction and different task families. Results from reasoning benchmarks do not automatically transfer to everyday conversation, long-term agents, or every current model. Some human-AI apology studies use scenario-based experiments and measure reported satisfaction or intention, not whether an assistant becomes more accurate in real use. The reviewed studies use different definitions, tasks, and evaluation methods. Repository popularity is not treated as evidence of effectiveness.

This review therefore supports design choices and future evaluations, not a claim that the proposed instructions will work on every host. The next step is to test whether these rules improve correction accuracy without increasing false agreement, needless apologies, or unnecessary rewriting.

## References (APA 7)

Ashktorab, Z., Buccella, A., D'Cruz, J., Fowler, Z., Gill, A., Leung, K. Y., Magnus, P. D., Richards, J., & Varshney, K. R. (2025). *Who's sorry now: User preferences among rote, empathic, and explanatory apologies from LLM chatbots* [Preprint]. arXiv. https://arxiv.org/abs/2507.02745

Chen, A. W. (n.d.). *RARR: Researching and revising what language models say, using language models* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/anthonywchen/RARR

Gao, L., Dai, Z., Pasupat, P., Chen, A., Chaganty, A. T., Fan, Y., Zhao, V. Y., Lao, N., Lee, H., Juan, D.-C., & Guu, K. (2023). RARR: Researching and revising what language models say, using language models. In *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 16477–16508). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.acl-long.910

Gou, Z., Shao, Z., Gong, Y., Shen, Y., Yang, Y., Duan, N., & Chen, W. (2024). CRITIC: Large language models can self-correct with tool-interactive critiquing. In *International Conference on Learning Representations (ICLR 2024).* https://proceedings.iclr.cc/paper_files/paper/2024/hash/fef126561bbf9d4467dbb8d27334b8fe-Abstract-Conference.html

Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. In *International Conference on Learning Representations (ICLR 2024).* https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html

Jiang, D., Zhang, A., Wang, A., Andrews, N., & Khashabi, D. (2025). *Feedback friction: LLMs struggle to fully incorporate external feedback* [Preprint]. arXiv. https://arxiv.org/abs/2506.11930

Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the Association for Computational Linguistics, 12*, 1417–1440. https://doi.org/10.1162/tacl_a_00713

Kim, H., & Lee, S. W. (2026). Sorry, it's my fault: Politeness, attribution, and anthropomorphism in managing generative AI hallucinations. *International Journal of Information Management, 86*, Article 102996. https://doi.org/10.1016/j.ijinfomgt.2025.102996

Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B. P., Hermann, K., Welleck, S., Yazdanbakhsh, A., & Clark, P. (2023). Self-Refine: Iterative refinement with self-feedback. In *Advances in Neural Information Processing Systems* (Vol. 36). https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html

OpenAI. (n.d.). *Evals* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/openai/evals

Promptfoo. (n.d.). *Promptfoo: LLM evals and red teaming* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/promptfoo/promptfoo

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., & Perez, E. (2024). Towards understanding sycophancy in language models. In *International Conference on Learning Representations (ICLR 2024)*. https://proceedings.iclr.cc/paper_files/paper/2024/hash/0105f7972202c1d4fb817da9f21a9663-Abstract-Conference.html

Turel, O., & Cui, T. (2026). Apologizing artificial intelligence: Designing and evaluating effective AI apologies after errors. *AI & Society, 41*, 7347–7364. https://doi.org/10.1007/s00146-026-03067-w

UK AI Security Institute. (n.d.). *Inspect AI* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/UKGovernmentBEIS/inspect_ai



Yan, J., Luo, Y., & Zhang, Y. (2024). RefuteBench: Evaluating refuting instruction-following for large language models. In *Findings of the Association for Computational Linguistics: ACL 2024* (pp. 13775–13791). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.findings-acl.818

Zhu, Y., & Lu, X. (2025). Being responsible or affable: Investigating the effects of AI error correction behaviors on user engagement. *Decision Support Systems, 198*, Article 114542. https://doi.org/10.1016/j.dss.2025.114542
