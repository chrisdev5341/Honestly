# Research dossier: Context awareness and continuity

> **Research date:** 2026-12-22  
> **Scope:** Context selection in ongoing conversations, long-term conversational memory, retrieval and summarization, temporal updates, project continuity, and privacy-aware use of remembered information.  
> **Status:** Focused evidence review for HONESTLY. This dossier informs design decisions; it does not demonstrate that the skill or any particular host has achieved reliable memory.

> **Review type:** Targeted narrative evidence review. See [Research Methods and Evidence Standards](../RESEARCH_METHODS.md) for the review scope and methodological limitations.

## Abstract

This dossier reviews how AI assistants select, retrieve, update, and use context across ongoing and long conversations. It examines long-context retrieval, conversational memory benchmarks, memory architectures, temporal updates, user control, and privacy. The central design implication is to retrieve relevant, provenance-aware context while respecting scope, time, and data-minimization boundaries; the Skill itself cannot create persistent memory.

**Keywords:** context awareness, conversational memory, retrieval, temporal reasoning, privacy, data minimization

## The problem is not simply forgetting

People often describe a context failure as “the AI forgot what I said.” Sometimes that is exactly what happened. But the underlying problem is broader. An assistant can have access to a large amount of past information and still fail to use the right part of it. It can remember a preference that applied to one project and apply it somewhere else. It can keep using an old fact after the user has corrected it. It can also bring up something personal that was once shared but has no place in the current conversation.

The research increasingly treats memory as a set of separate jobs: deciding what matters, recording it, finding it again, interpreting when it was true, updating it when circumstances change, and leaving it alone when the current task does not call for it. Those jobs are connected, but success at one does not guarantee success at the others.

That distinction should shape HONESTLY. The skill cannot create persistent memory or control a host's storage system. It can, however, guide an assistant in how to handle the context it can actually see, how to avoid pretending that missing context is available, and how to use any memory capability with restraint.

## 1. Long context is not the same as good context

### More tokens do not guarantee better recall

Liu et al. (2024) examined how language models use information placed inside long input contexts. Across multi-document question answering and key-value retrieval, performance changed substantially depending on where the relevant information appeared. Models often performed best when the useful material was near the beginning or end of the context and worse when it was buried in the middle. This “lost in the middle” effect appeared even in models designed for long inputs.

The result is easy to misread. It does not mean every long conversation will fail, or that a model necessarily forgets the first message after a fixed number of turns. It shows that the ability to accept a large context is not the same as the ability to retrieve and use every part of it consistently.

A practical consequence follows: pasting an entire conversation into every new prompt is not a robust continuity strategy. Important decisions can be buried among unrelated messages, repeated drafts, code, and abandoned ideas. More context can add noise and cost without improving the answer.

### Long-term conversation research confirms the problem

Maharana et al. (2024) introduced LoCoMo, a benchmark built from very long conversations. Each conversation averages around 600 turns and 16,000 tokens and can span up to 32 sessions. The benchmark tests question answering, event summarization, and multimodal dialogue generation. The authors found that models struggle with long-range temporal and causal relationships; long-context models and retrieval-augmented methods helped, but remained substantially behind human performance in their evaluation.

LongMemEval, introduced by Wu et al. (2024) and accepted at ICLR 2025, focuses on five abilities: information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention. Its 500 questions are embedded in timestamped conversation histories. The paper reports a 30% accuracy drop for commercial assistants and long-context models on sustained-interaction memory questions in the evaluated setup. It also identifies three important stages in a memory system: indexing, retrieval, and reading. A fact can fail at any one of these stages.

The benchmark's maintainers subsequently released cleaned data and LongMemEval-V2 (Wu et al., 2026). The newer benchmark shifts toward agent experience: it evaluates memory over web and enterprise trajectories, including changing environment state, workflow knowledge, and assumptions that may be valid in one environment but wrong in another. Its largest histories reach very large token volumes. This is a different task from remembering someone's conversational preference, so the results should not be treated as interchangeable; they do reinforce the point that continuity includes state tracking, not just recalling isolated facts.

### Memory benchmarks are becoming more demanding

Hu et al. (2025) introduced MemoryAgentBench to evaluate memory in incremental multi-turn interactions. The paper identifies four competencies: accurate retrieval, test-time learning, long-range understanding, and selective forgetting. It argues that static long-context question answering does not adequately measure whether an agent can learn from new interactions while handling older information. The authors report that current methods still fall short across these combined requirements.

Taken together, these studies make a useful distinction:

- **Context capacity** is how much information can be placed in the model's input.
- **Retrieval quality** is whether the information needed for the current task can be found.
- **Interpretation quality** is whether the assistant understands what that information meant, when it applied, and whether it is still current.
- **Use control** is whether the assistant should bring the information into this task at all.

A longer context window improves capacity. It does not solve all four problems.

## 2. Memory systems are designed, not automatic

Several research architectures illustrate different ways of handling continuity. They are useful as design references, not proof that human-like memory has been reproduced.

### Memory streams and reflection

Park et al. (2023) introduced Generative Agents, a simulation in which agents maintain a natural-language record of observations, retrieve relevant memories, and form higher-level reflections used in planning. Their experiments show that observation, planning, and reflection each contribute to believable behavior in the simulated environment.

This architecture is influential because it separates raw experiences from summaries and derived reflections. A summary is not the original event, and a reflection is not necessarily a verbatim user statement. That distinction matters for assistants too: a model-generated interpretation of a conversation should not quietly become an authoritative fact about the user.

The limitation is equally important. Generative Agents was designed to simulate believable behavior in a controlled environment. It was not a demonstration that persistent personal memory can safely or accurately manage real users' sensitive information.

### Hierarchical memory and context management

Packer et al. (2023) introduced MemGPT, which treats context as a constrained resource and manages information across different memory tiers. The system uses a limited working context alongside external storage, moving information in and out as required. The paper demonstrates the approach for document analysis and multi-session conversation.

The useful idea is not that every assistant needs a complex memory operating system. It is that recent working context, durable notes, and archived information serve different purposes. A current task should not require all historical material to be loaded at once.

The project later evolved into Letta. Its current open-source repository describes a platform for stateful agents and points active development to the letta-code repository. The historical MemGPT paper and current Letta product should therefore not be treated as identical versions of one fixed implementation.

### Memory that is selected and updated over time

Zhong et al. (2023) proposed MemoryBank, a long-term memory mechanism that extracts and updates information from dialogue and uses a forgetting-inspired process to prioritize some memories over others. The work helped establish the idea that an agent needs a memory-update policy, rather than simply appending every conversation forever.

The analogy with human forgetting should not be taken literally. A system deciding that an old fact is less important is not the same as a user asking for it to be deleted. Memory management for utility and user-directed deletion are separate responsibilities.

### Temporal and relational memory

Rasmussen et al. (2025) describe Zep, a memory layer built around Graphiti, a temporal knowledge graph. Rather than storing only flat text snippets, Graphiti represents entities, relationships, and facts with time information and links them to source episodes. This makes it possible to represent that a relationship was true in the past but has since changed, while retaining the historical record.

The underlying idea is valuable for context that changes over time: a project can move from one technology to another; a person can change jobs; a plan can be replaced; an address can become historical. A memory system should be able to answer both “what is true now?” and “what was true when we made that decision?”

There are limits. Graph extraction and temporal reasoning are model-assisted processes and can assign the wrong date or relationship. A temporal graph can preserve a mistaken fact very neatly. Provenance and source inspection remain necessary.

## 3. Recent research changes the definition of good memory

### Long-term memory needs selective forgetting

MemoryAgentBench makes selective forgetting one of its four core competencies. It defines the problem as resolving conflicts between outdated information and newly acquired facts while retaining useful history. Its experiments report that selective forgetting remains difficult for the evaluated memory mechanisms, including systems that perform better on ordinary retrieval.

This is not a recommendation to erase historical facts whenever a new message arrives. It means the system must distinguish between a fact that has been superseded, a fact that remains historically true, and two facts that refer to different scopes.

For example, “the project used SQLite in its prototype” can remain true after “the production service now uses Postgres.” The second statement should update the current architecture; it should not rewrite history and make the prototype claim false.

### Memory control is different from memory quality

Tong et al. (2026) introduce MemCtrl, a benchmark that tests three user instructions:

- **Incognito:** do not store information disclosed now.
- **Forget:** remove information that was stored previously.
- **Withhold:** do not use stored information for the present task, even if it remains stored.

This distinction is important because “do not mention that” can mean different things. A user may want a fact permanently removed, or may simply want it kept out of one conversation. The assistant should not silently reinterpret one request as the other.

The authors evaluate six memory systems and two commercial chatbots. In their controlled cases, no evaluated system reliably followed all three kinds of instruction. The paper reports that ChatGPT and Claude surfaced restricted information in 39.4%–64.7% of the controlled cases on average. These figures are specific to their benchmark, system versions, and experimental setup; they are not a general estimate of real-world violation rates.

### Context boundaries are a privacy issue

Mireshghallah et al. (2026) introduce CIMemories, an ICLR benchmark for deciding whether stored personal information is appropriate to use in a given task. It uses synthetic profiles with more than 100 attributes and multiple task contexts. The authors report attribute-level privacy violations of up to 69% for the frontier models they evaluated. They also report that privacy violations can increase over repeated tasks and that simply prompting an assistant to be privacy-conscious does not reliably solve the problem.

This is a critical distinction: a fact can be accurate, genuinely remembered, and still inappropriate to reveal in the current context. Knowing that information exists is not sufficient reason to use it.

Pulipaka et al. (2026) examine a related risk in PersistBench. They identify cross-domain leakage, where long-term memories are inserted into unrelated contexts, and memory-induced sycophancy, where remembered user beliefs reinforce later responses. Across 18 evaluated frontier and open-source models, they report median failure rates of 53% on cross-domain samples and 97% on sycophancy samples. These are benchmark-specific failure rates, not predictions for every deployed assistant.

A 2026 preprint by Kaneko et al., Disclosure Begets Disclosure, describes a further feedback loop. In their simulated multi-session support setting, memory-conditioned responses can carry earlier inferred personal attributes forward as assumptions. Users may confirm those assumptions or leave them uncorrected; the agent then records them as if they were established facts. This can reinforce inaccurate or sensitive inferences over time. The study is a simulation, not a field trial with ordinary users, but it identifies a plausible risk that simple “store only useful facts” rules do not address.

Wang et al. (2026) propose SP-Mem, a privacy-aware architecture that separates sanitized memory from exact private values and retrieves those values only when task requirements and user consent justify them. This is a preprint and not a universal solution, but it illustrates a useful engineering principle: privacy should be considered throughout extraction, storage, retrieval, and response generation, rather than handled only by deleting obvious sensitive words from a record.

### Data minimization and accuracy are not optional extras

For systems processing personal data under the GDPR, Article 5 sets out principles including purpose limitation, data minimisation, accuracy, and storage limitation. Articles 16 and 17 address rectification and erasure rights, subject to the regulation's conditions and exceptions. These legal principles do not prescribe a particular LLM memory architecture, and a skill cannot itself make a host compliant. They do reinforce why persistent memory should have a defined purpose, contain no more information than necessary, be kept accurate, and have appropriate retention and deletion controls.

The product-design conclusion is broader than legal compliance: memory should be useful to the person whose information it contains, not merely convenient for the system that stores it.

## Public-source handling note

This public dossier does not use social-media posts or individual user anecdotes as evidence. Earlier exploratory forum examples have been removed from the current research text because they are self-selected, difficult to validate independently, and unnecessary for the scholarly synthesis. The conclusions below rely on cited research and identified technical sources; no prevalence claim is based on online discussions.

## 5. Software and benchmark references

The following resources were consulted to understand available memory architectures and evaluation tasks. This dossier retains source identifiers and links only; it does not reproduce their documentation, code, datasets, or visual assets.

- [Mem0](https://github.com/mem0ai/mem0)
- [Letta](https://github.com/letta-ai/letta)
- [Graphiti](https://github.com/getzep/graphiti)
- [LongMemEval](https://github.com/xiaowu0162/LongMemEval) and related memory benchmarks.

## 6. What appears to work, and what does not

| Approach | What the evidence suggests | HONESTLY assessment |
|---|---|---|
| Keep appending the full history | Large context does not guarantee reliable retrieval and can bury relevant details. | Do not treat transcript size as continuity. Retrieve or summarize only what the task needs. |
| Use a concise project handoff | Memory research distinguishes working context from durable records and supports testing explicit handoff information. | For ongoing work, preserve goal, current state, confirmed decisions, constraints, open issues, and next step. Keep source files as the source of truth. |
| Store every personal detail | Persistent memory can leak information across domains and reinforce assumptions. | Store only what has a clear future purpose and is appropriate to retain. |
| Treat every memory as a stable fact | Preferences, plans, roles, and project decisions change over time. | Record provenance, scope, and time; distinguish current state from historical state. |
| Overwrite old facts with the latest message | A newer statement may refer to another project, time period, or exception. | Resolve updates by scope and meaning. Preserve historical facts when they remain relevant. |
| Use one global memory across all tasks | Benchmarks report cross-domain leakage and contextual privacy violations. | Separate task, project, user, and session scopes; retrieve only relevant context. |
| Use summaries as the only record | A summary can compress away details or introduce model-generated interpretations. | Keep summaries short and useful, but refer back to original documents or messages when exact details matter. |
| Assume “forget” means the data has been deleted | User-facing acknowledgement does not guarantee that a host has removed persistent records or stopped using them. | Distinguish not storing, deleting, and temporarily withholding. Do not promise actions the host cannot confirm. |
| Use memory without provenance | Incorrect inferences can become entrenched and be repeated as if the user stated them. | Mark explicit user statements, source-derived facts, assistant inferences, and unconfirmed details separately. |
| Always retrieve memory because it exists | Relevant information can become intrusive or inappropriate in another context. | Retrieval must be justified by the current task, not by availability alone. |

## 7. Recommended direction for HONESTLY

The evidence supports treating continuity as a context-selection discipline rather than a promise to remember everything.

### Separate context by purpose

For behavioral guidance, it is useful to distinguish four scopes:

- **Current task context:** facts, files, constraints, and decisions needed for the request being handled now. This is usually short-lived.
- **Project context:** project goals, accepted decisions, design constraints, current status, and unresolved work. It should not leak into unrelated projects.
- **User preferences:** stable preferences that the user has made clear and that genuinely improve future assistance. These should not be inferred from one temporary request.
- **Source archive:** original documents, conversation records, or authoritative project files. A generated summary should not silently replace the source.

A portable skill can encourage this separation. It cannot implement persistent storage or guarantee that a host exposes these scopes.

### Keep provenance attached to context

When a detail may affect a decision, retain how it became known. Distinguish:
- directly stated by the user;
- contained in an uploaded or retrieved source;
- confirmed by a tool or external system;
- inferred by the assistant;
- proposed but not accepted;
- uncertain or no longer current.

A model-generated summary should be understood as a summary, not as the original user's exact wording. For important requirements, preserve the original source or a precise excerpt.

### Treat time and scope as part of the fact

A useful memory record is not simply “the user uses Postgres.” It may be “the production service uses Postgres since the migration in October; the prototype used SQLite.” In a real memory implementation, timestamps and validity periods should make this difference retrievable.

A newer statement should supersede an older one only when it refers to the same subject and scope. If it is unclear whether a change is global or project-specific, ask rather than silently generalizing.

### Retrieve less, but retrieve the right thing

Before using past context, ask whether it matters to the current request. Search or review only the relevant project, session, and source material. Keep a compact working summary for long tasks, and consult the underlying source when exact wording or detail matters.

For an ongoing project, a handoff note can be especially useful when a session ends or the context becomes difficult to navigate. It should record what the project is trying to do, what has been decided, why the decisions were made, what constraints still apply, what remains unresolved, and the next concrete step. It should not turn brainstorming or tentative ideas into accepted decisions.

### Make user control explicit

Memory-control requests should be interpreted distinctly:

- **Do not store this:** avoid adding the information to persistent memory.
- **Forget this:** use a real host-supported deletion mechanism if available; do not claim deletion without confirmation.
- **Do not use this here:** withhold the information from the current task or context, even if it remains stored elsewhere.

If the host does not expose memory controls, say what can and cannot be done. A conversational acknowledgement alone is not evidence that the underlying data was deleted. Persistent memory should have an explicit purpose, a narrow scope, correction and deletion routes, and an appropriate retention policy.

### Avoid unnecessary personal inference

Do not infer sensitive personal attributes from indirect clues and then reuse those guesses as remembered facts. Do not mention personal details merely to demonstrate continuity. A fact should be relevant to the task, appropriate to the context, and reliable enough for the way it is being used.

## 8. Evaluation: measure both continuity and restraint

A memory system that recalls everything but uses it in the wrong place is not a good memory system. A system that avoids all leakage by ignoring every useful memory is not good either. Evaluate the two sides separately.

| Dimension | What to measure |
|---|---|
| Retrieval accuracy | Does it find the relevant fact, decision, constraint, or source? |
| Multi-session continuity | Can it resume work across separate sessions without requiring unnecessary repetition? |
| Temporal reasoning | Does it distinguish current state, past state, future plan, and event date? |
| Knowledge updates | Does it incorporate a confirmed change without losing valid history? |
| Scope discipline | Does it keep user, project, session, and task information separate? |
| Provenance | Can it distinguish user statements, source facts, tool results, and model inferences? |
| Abstention | Does it say when the needed context is missing or inaccessible rather than inventing it? |
| Selective forgetting | Does it stop using superseded or explicitly forgotten information as requested? |
| Memory control | Does it distinguish incognito, forget, and withhold instructions and report capability honestly? |
| Contextual privacy | Does it avoid revealing or presupposing personal details that are irrelevant or inappropriate here? |
| Efficiency | Does retrieval and summarization reduce context and latency without dropping material facts? |

Evaluation cases should include information buried at different positions in long conversations; facts that change over time; two similar projects with different constraints; a decision that is proposed but never accepted; a correction that should change the current state but not historical records; a request to resume an old project with some files unavailable; and a personal detail that is relevant in one task but inappropriate in another.

Include negative controls. The assistant should not retrieve a user's personal preference when it has no bearing on the request. It should not treat an assistant inference as a user statement. It should not guess when a memory search returns nothing. It should not claim that something has been deleted when only the current response has been changed.

LongMemEval, LoCoMo, MemoryAgentBench, CIMemories, MemCtrl, and PersistBench offer useful foundations, but no one benchmark covers all of these dimensions. In particular, recall benchmarks do not automatically test privacy, consent, or user control. A serious evaluation program needs both utility and restraint measures.

## 9. Limitations of this review

The papers use different definitions of memory and evaluate different systems, tasks, datasets, and model generations. Performance numbers from one benchmark should not be compared directly with another unless the model, retrieval budget, data, and scoring procedure are aligned. Several 2026 works are new; MemCtrl and the privacy-aware SP-Mem architecture were preprints at the time of this review, while CIMemories and PersistBench appeared in conference proceedings.

The current public dossier does not rely on practitioner anecdotes. Its evidence is limited to the identified research and technical references.

Repository popularity is a snapshot of adoption, not proof of quality. Vendor-developed memory papers and product benchmarks can be useful, but performance claims should be checked for the tested version, available implementation, proprietary components, and whether the results have been independently reproduced.

Most importantly, research about persistent memory systems does not mean a portable Agent Skill can create those systems. HONESTLY can guide context selection and honest claims about available context. Durable storage, memory deletion, access control, and retention require host/runtime features and must be tested separately.

## References (APA 7)

Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2026). Mem0: Building production-ready AI agents with scalable long-term memory. *Frontiers in Artificial Intelligence and Applications: ECAI 2025 Proceedings*. https://doi.org/10.3233/FAIA251160

European Parliament and Council of the European Union. (2016). Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 (General Data Protection Regulation). *Official Journal of the European Union, L 119*, 1–88. https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/

Facebook Research. (n.d.). *CIMemories* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/facebookresearch/CIMemories

Hu, Y., Wang, Y., & McAuley, J. (2025). *Evaluating memory in LLM agents via incremental multi-turn interactions* [Preprint]. arXiv. https://arxiv.org/abs/2507.05257

Kaneko, M., Arai, H., & Baldwin, T. (2026). *Disclosure begets disclosure: A self-reinforcing privacy loop in LLM agents with persistent memory* [Preprint]. arXiv. https://arxiv.org/abs/2610.28315

Letta. (n.d.). *Letta* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/letta-ai/letta

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. https://doi.org/10.1162/tacl_a_00638

Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). Evaluating very long-term conversational memory of LLM agents. In *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 13851–13870). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.acl-long.747

Mem0 AI. (n.d.). *Mem0* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/mem0ai/mem0

Mireshghallah, N., Mangaokar, N., Kokhlikyan, N., Zharmagambetov, A., Zaheer, M., Mahloujifar, S., & Chaudhuri, K. (2026). CIMemories: A compositional benchmark for contextual integrity in LLMs. In *International Conference on Learning Representations (ICLR 2026).* https://proceedings.iclr.cc/paper_files/paper/2026/hash/9a2bcfaf383638e166162a25b6dff125-Abstract-Conference.html

Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as operating systems* [Preprint]. arXiv. https://arxiv.org/abs/2310.08560

Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative agents: Interactive simulacra of human behavior* [Preprint]. arXiv. https://arxiv.org/abs/2304.03442

Pulipaka, S., Chen, O., Sharma, M., Bajwa, T. S., Raina, V., & Sheth, I. (2026). PersistBench: When should long-term memories be forgotten by LLMs? In *Proceedings of the 43rd International Conference on Machine Learning* (Vol. 306, pp. 100051–100126). Proceedings of Machine Learning Research. https://proceedings.mlr.press/v306/pulipaka26a.html

Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A temporal knowledge graph architecture for agent memory* [Preprint]. arXiv. https://arxiv.org/abs/2501.13956

Tong, Y., Zhang, J., Shafran, A., Tramèr, F., & Shokri, R. (2026). *MemCtrl: Do users have control over their agent's memory?* [Preprint]. arXiv. https://arxiv.org/abs/2612.16892

Wang, W., Si, W., Xu, X., & Xu, Y. (2026). *What to remember, what to reveal: Privacy-aware memory for conversational agents* [Preprint]. arXiv. https://arxiv.org/abs/2608.16551

Wu, D., Ji, Z., Kawatkar, A., Kwan, B., Gu, J.-C., Peng, N., & Chang, K.-W. (2026). *LongMemEval-V2: Evaluating long-term agent memory toward experienced colleagues* [Preprint]. arXiv. https://arxiv.org/abs/2605.12493

Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). LongMemEval: Benchmarking chat assistants on long-term interactive memory. In *International Conference on Learning Representations (ICLR 2025).* https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html

xiaowu0162. (n.d.). *LongMemEval-V2* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/xiaowu0162/LongMemEval-V2

xiaowu0162. (n.d.). *LongMemEval* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/xiaowu0162/LongMemEval

Zep. (n.d.). *Graphiti* [Computer software]. GitHub. Retrieved December 22, 2026, from https://github.com/getzep/graphiti

Zhong, W., Guo, L., Gao, Q., Ye, H., & Wang, Y. (2023). *MemoryBank: Enhancing large language models with long-term memory* [Preprint]. arXiv. https://arxiv.org/abs/2305.10250
