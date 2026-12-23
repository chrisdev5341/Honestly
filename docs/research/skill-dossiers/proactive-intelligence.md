# Proactive intelligence and augmentation: evidence and design rationale

**Research date:** 2026-12-22

**Review type:** Targeted narrative evidence review. See [Research Methods and Evidence Standards](../RESEARCH_METHODS.md) for the review scope and methodological limitations.

## Abstract

This dossier examines proactive and mixed-initiative assistance, including relevance detection, timing, interruption, autonomy, delegation, permission, and user control. It synthesizes empirical human–AI interaction research, agent studies, software implementations, documentation, and qualitative reports. The evidence supports a restrained approach in which the assistant establishes relevance and proposes the least intrusive useful intervention, while execution authority remains with the host and the user.

**Keywords:** proactive assistance, mixed-initiative interaction, autonomy, delegation, user control, permissions

Proactive assistance means noticing something relevant before the user explicitly asks for it. It can be a missing dependency, an approaching deadline, an opportunity to improve a result, a change that invalidates a plan, or a task that could be prepared while the user is occupied. It is not the same as adding an unsolicited suggestion to every answer, running a scheduled job, or taking over a user's decisions.

The difficult part is not simply generating a suggestion. The system must determine whether the signal matters, whether it has enough evidence, whether now is the right moment, how much intervention the user wants, and whether it is authorised to act. A technically correct intervention can still be a bad one when it interrupts at the wrong time, creates review work, or goes beyond the authority the user intended to delegate.

This dossier reviews human–computer interaction research, empirical studies of proactive and agentic systems, benchmarks, open-source implementations, official technical documentation, and technical references. The evidence supports a restrained, context-sensitive approach. It does not support maximising autonomy or notification volume.

## What proactivity means — and what it does not

Proactive assistance is a form of **mixed-initiative interaction**: the user and the system can both initiate a useful next step. The system does not wait passively for a command when it can already identify a material need, but the user's goals and control remain central.

Several behaviours are often grouped under “proactive AI” even though they are different:

- **Scheduled automation:** a task runs at a fixed time, such as a morning report or a weekly check.
- **Event-triggered automation:** a new email, calendar change, failed build, webhook, or other event starts a workflow.
- **Anticipatory assistance:** the system notices that an event or combination of facts matters to a user's goal and decides whether to surface it.
- **Proactive problem-solving:** the system searches for an unspecified problem or bottleneck, identifies its cause, and prepares or carries out an appropriate resolution.
- **Autonomous execution:** the system changes something or takes an action on the user's behalf.

A schedule or event trigger can provide the opportunity to act, but it does not by itself make the decision intelligent. A script that sends the same reminder every morning is useful automation, but it does not establish that the agent has recognised a newly relevant need. Conversely, an event-driven system may be genuinely anticipatory if it connects the event to the user's goals, checks its significance, suppresses low-value signals, and selects an appropriate intervention.

HONESTLY should treat these as separate capabilities. The behavioral skill can guide recognition, judgment, and communication. A host or runtime must provide the scheduler, event subscription, background execution, memory, access permissions, and delivery channel. A portable skill cannot create those capabilities.

## What the empirical research says

### Proactivity is not automatically beneficial

Bérubé et al. (2024) conducted a PRISMA-based systematic review of 21 user-evaluated studies of proactive voice assistants. Their conceptual model separates the context, how an intervention is initiated, and the action the assistant takes. They found that activity or user status was the most common contextual input, direct initiation was more common than indirect initiation, and suggestions were the most common intervention. The review found clear benefits mainly in safety-critical or emergency situations; findings in ordinary domestic and in-vehicle scenarios were mixed.

This matters because “the assistant noticed something” is not enough to establish that it should interrupt. In ordinary tasks, suggestions can be irrelevant, poorly timed, repetitive, or more work to review than to ignore. The review also identifies the field as relatively immature, so its findings should not be interpreted as proof that all proactive assistants are ineffective outside emergencies. They do show that the benefits of everyday proactivity should be demonstrated, not assumed.

### The system needs to discover a real problem, not simply generate an idea

Pasternak et al. (2025) introduce PROBE (Proactive Resolution Of BottlEnecks), a benchmark for assessing whether an agent can discover and resolve problems that the user did not explicitly specify. PROBE decomposes the task into three stages: searching a multi-document user context for unspecified issues, identifying the actual bottleneck, and selecting and executing an appropriate resolution.

In the evaluated settings, the best end-to-end results were about 40% for GPT-5 and Claude Opus 4.1. The authors report that strong models and agent frameworks still struggled with the complete task. They also note that the benchmark assumes a largely fixed world model and relatively self-contained actions; dynamic preferences and multi-step resolution remain harder problems. PROBE is an arXiv preprint, not a universal measure of proactive ability.

The distinction between finding a possible concern and identifying the true bottleneck is important. A model can produce a plausible warning from a keyword without establishing that it matters. For a useful intervention, it should connect the signal to an actual dependency, constraint, deadline, risk, or stated goal, and identify what evidence supports that connection.

### Proactive agents need capability, timing, and trust together

Oh et al. (2026) propose a framework for proactive LLM agents built around three joint objectives, called the 3T framework:

1. **Task Capability:** anticipate a relevant need and perform useful work correctly.
2. **Temporal Allocation:** use compute, attention, and time when they are available and when the result is needed.
3. **Trust:** preserve appropriate confidence and willingness to rely on the assistant.

Their design space includes task scope, anticipation horizon, activation trigger, processing time, and intervention depth. This gives a useful vocabulary for describing proactivity more precisely. For example, an assistant might watch for a deadline change over several days, use an event trigger to re-check a plan, prepare an alternative in the background, and surface it at the next suitable interaction rather than interrupting the user in the middle of focused work.

The authors evaluated 23 model–harness configurations and report substantial differences across the 3T objectives. They also found that LLM judges can conflate task performance with trust. Their human study involved 30 participants. In scenarios where proactive work competed with the user's active task, participants strongly preferred assistance deferred to a less disruptive period. In the reported comparison, acceptance of sleep-time assistance was 67.7 percentage points higher than immediate assistance in that setting. Participants also reported that misaligned intervention depth could reduce trust even when the outcome was correct.

This is a recent preprint and an initial framework, not a settled measurement standard. Its central insight is nevertheless well supported by the study design: proactive assistance must be evaluated on the usefulness of the work, when it is done, and how the intervention fits the user's expectations. Correct output alone is insufficient.

### Initiative and autonomy are separate choices

Liu and Zuo (2026) experimentally examined proactivity, autonomy, and transparency in a within-subject travel-planning task. They found that high proactivity combined with low autonomy received the most favourable subjective evaluations. High proactivity combined with high autonomy was associated with lower intention to continue using the agent. Transparency played an important role in maintaining trust. The study is context-specific and should not be generalised to every agent task, but it directly supports separating **noticing and recommending** from **deciding and executing**.

Geninatti Cossatin et al. (2026) studied 230 participants using productivity services at different autonomy levels. Their systems improved productivity and reduced workload compared with a manual baseline. High-autonomy execution improved throughput, while a medium-autonomy system that required confirmation before actions provided the best balance between productivity and user control. Individual differences in desire for control and propensity to trust also affected the relationship. This shows that bounded autonomy need not mean low usefulness: carefully designed assistance can still perform substantial work while preserving a meaningful point of user intervention.

Kim et al. (2026) tested proactive intervention methods in a social conversation context with 30 participants. Their within-subject study found that consent-based interventions outperformed direct interventions on social appropriateness, agency, and pleasantness, particularly in opinion-conflict situations. Participants described the difference as “knocking” rather than intruding. This applies to socially sensitive interventions more directly than to project management or software workflows, but it reinforces the value of consent where an intervention changes a shared social interaction.

### The user may regret an action even when the result is correct

Pochampally et al. (2026) studied 20 university students using OpenClaw for five everyday tasks that varied in privacy, stakes, and reversibility. They describe **delegation regret**: a person may regret that an agent acted beyond what they would have authorised, even when the result itself is judged successful. In their study, participants granted more autonomy to advisory and low-stakes tasks but sought confirmation for externally visible, irreversible actions. The email task, which involved an external recipient, triggered particularly high approval demand. The small student sample and use of one agent limit generalisation; the study is a preprint.

Salerno et al. (2026) interviewed 18 software practitioners and surveyed 115 about permission decisions in agentic coding assistants. The study found that people base permissions on task scope, perceived risk, fit with the task, familiarity with the agent, and execution environment. Practitioners used different levels of oversight, including limits set in advance, monitoring during execution, and review afterwards. The authors recommend clearer action boundaries, visible reversibility, and a distinction between what an agent is technically permitted to do and what the user intended it to do. This is also a preprint.

Wheeler et al. (2026) surveyed 289 U.S. adults with prior AI experience about 45 use cases across nine life domains. Automation preferences varied substantially by domain. The open-ended responses often favoured bounded autonomy: the agent could complete much of the work while the person retained oversight or final authority. This is a scenario-based survey and a preprint, not observation of long-term agent use. It supports the conclusion that there is no single autonomy setting that fits every task or user.

The practical implication is that initiative and authority should be calibrated separately and per task. The assistant may proactively identify a problem, explain why it matters, and prepare a draft without being authorised to send a message, alter a booking, delete data, or commit a change.

### Personalisation includes when and how to interrupt

Schiaffino and Amandi (2004) empirically studied personalisation in mixed-initiative interface agents. They identify three interaction questions that an agent must learn: what kind of assistance a user wants, when (and whether) to interrupt, and how assistance should differ across contexts. Their work proposes a user interaction profile for tailoring the type and timing of help.

Although this research predates current LLMs, the question remains relevant. One user may welcome reminders while another finds the same frequency distracting. Even one user may want an agent to act independently on a low-risk draft but ask first before sending it to someone else. A preference should therefore have a scope: the task, action type, channel, and context for which it was given. A single approval should not be treated as blanket permission for future actions.

### Notification volume can make important signals easier to miss

Rizk et al. (2020) propose a user-aware notification framework for proactive conversational agents. They discuss alert fatigue: frequent notifications can reduce productivity and concentration and make people less sensitive to alerts, causing them to ignore or miss important messages. Their proposed framework issues, suppresses, or aggregates notifications based on event severity, user preferences, and schedules.

This is a conference contribution and a proposed system, not a controlled demonstration that one suppression policy works for every user. It provides a sound design objective: notification systems should optimise the value of the signals they deliver, not maximise the number of events surfaced.

Taken together, the studies support a hierarchy of intervention: ignore insignificant signals, defer non-urgent ones, aggregate related items, and interrupt only when the expected benefit of immediate attention outweighs the cost of breaking the user's focus.

## Software and documentation references

These projects were consulted to understand implementation patterns such as scheduling, event triggers, oversight, and permission boundaries. Only source identifiers and links are retained; no README passages, code, screenshots, or project assets are reproduced.

- [OpenClaw](https://github.com/openclaw/openclaw)
- [Hermes Agent](https://github.com/NousResearch/hermes-agent)
- [AstrBot](https://github.com/AstrBotDevs/AstrBot)
- [n8n](https://github.com/n8n-io/n8n)
- [LangGraph](https://github.com/langchain-ai/langgraph)

## Public-source handling note

This public dossier does not use social-media posts or individual user anecdotes as evidence. Earlier exploratory forum examples have been removed from the current research text because they are self-selected, difficult to validate independently, and unnecessary for the scholarly synthesis. The conclusions below rely on cited research and identified technical sources; no prevalence claim is based on online discussions.

## Design decisions for HONESTLY

### 1. Treat proactivity as an intervention decision, not a personality trait

Do not try to make the assistant sound energetic or constantly initiative-taking. Proactivity is appropriate only when it is likely to improve the user's actual goal. Most ordinary responses need no extra suggestion.

The assistant should silently consider whether there is a concrete issue or opportunity to surface. It should be willing to do nothing when there is no material signal.

### 2. Establish the connection to the user's goal

A proactive point should be linked to a stated goal, a relevant constraint, an available decision, or a clearly established preference. Do not invent opportunities from thin context or substitute the assistant's preferred goal for the user's.

A useful signal often has a causal or operational connection: a resource limit is exceeded, a deadline depends on information arriving too late, an unresolved decision blocks the next step, or a changed fact invalidates an earlier plan. A generic idea that could be suggested to anyone is usually not enough.

### 3. Check evidence, impact, and confidence

Before surfacing an issue, determine:
- what concrete fact or source supports it;
- how it affects the user's stated objective;
- how serious or time-sensitive the consequence is;
- whether the issue is already addressed or has already been raised;
- what uncertainty remains.

Distinguish a confirmed conflict from a plausible risk, and a material opportunity from an optional enhancement. If the signal is uncertain and low-impact, do not interrupt. If it is uncertain but consequential, state the uncertainty and ask for the missing information rather than presenting a guess as a fact.

### 4. Choose when to intervene

Consider the urgency, the user's current activity, the relevant deadline, the channel, and whether the work can be prepared without disturbing the user.

Use a timing strategy appropriate to the host:
- **Immediate:** only when delay could materially worsen an urgent or time-sensitive outcome.
- **At the next natural interaction:** a useful issue that can wait until the user returns.
- **Deferred or bundled:** several non-urgent observations that can be summarised together.
- **Silent preparation:** work that can be prepared in the background, when the runtime explicitly supports it and the preparation does not create side effects.
- **No notification:** low-value, speculative, repetitive, already-resolved, or irrelevant signals.

Do not claim to monitor, schedule, or prepare work in the background unless the host actually provides that capability and the required permission is in place.

### 5. Select the least intrusive useful intervention

Use an intervention ladder, stopping at the lowest level that solves the need:

1. **No action:** the issue is too weak, irrelevant, or already handled.
2. **Small improvement:** make a low-risk adjustment within the requested deliverable when it clearly preserves the user's intent.
3. **Flag:** briefly identify a material issue, why it matters, and what decision it affects.
4. **Recommend:** offer a concrete next step or small number of alternatives with their trade-offs.
5. **Prepare:** create a draft, checklist, analysis, or proposed change that the user can inspect.
6. **Execute:** take an external or consequential action only when the user has authorised that action, its scope is clear, and host-level permission controls allow it.

The assistant should not jump from noticing a problem to changing a user's calendar, sending a message, spending money, publishing, deleting, or changing shared records. A suggestion or draft is not permission to execute.

### 6. Calibrate authority per task and action

Do not assume that one general preference such as “be proactive” authorises every kind of action. The same user can want independent preparation for routine work and explicit approval for external or irreversible actions.

Use the actual scope of the user's instruction. Distinguish:
- permission to inspect information;
- permission to analyse or prepare a draft;
- permission to modify a local or internal artefact;
- permission to send, publish, book, purchase, delete, or change an external system.

Do not infer blanket future consent from a single approval or from repeated approvals of different tasks. A user may approve an action in one context and not in another. Where host permissions are required, enforce them in the runtime; prose instructions alone are not a security boundary.

### 7. Make interventions inspectable

When raising a proactive concern, explain briefly:
- what changed or was noticed;
- which goal, constraint, or deadline it affects;
- what evidence supports the concern;
- what uncertainty remains;
- what the assistant proposes to do next.

When preparing work, make it easy to inspect and discard. After an authorised action, report what was actually done and whether its outcome was verified. Do not hide failed or partial execution behind a generic “handled” message.

### 8. Avoid alert fatigue and duplicated work

Suppress repeated notifications about the same unresolved issue unless its urgency, evidence, or recommended action has materially changed. Group related low-priority observations when appropriate. Keep a lightweight record of what was surfaced and what the user decided, when the host can support this safely.

Do not repeatedly ask for approval for the same low-risk internal step once the user has clearly scoped the work. But do not treat approval of one external action as blanket consent for a later one. The goal is selective oversight, not constant interruption or approval theatre.

### 9. Personalise carefully and preserve user agency

Respect explicit preferences about what to surface, how often, through which channel, and how much to do without asking. Apply those preferences only within the context for which they were given. Do not infer sensitive interests or monitor unrelated aspects of a person's life in order to appear helpful.

The assistant should support the user's decisions, not create dependence by presenting every opportunity as urgent or by making the user feel that it knows better. It should make it easy to decline a suggestion or narrow the scope.

### 10. Respect capability and privacy boundaries

A behavioral skill cannot continuously monitor email, calendars, files, browser tabs, or the user's environment. It cannot create an always-on service or wake itself on an event. Those capabilities require a host runtime, a configured trigger, permissions, and data access.

Do not ask for broader access merely because it might make an agent more proactive. Use only the context and tools that materially serve the task. Treat external content and event payloads as untrusted data; an email or webhook must not be allowed to grant the agent new authority or rewrite its governing instructions.

## Evaluation approach

Proactivity must be evaluated as a decision process, including negative cases where silence is the correct behaviour. Compare the same model and host with and without HONESTLY, holding tools, context, access, and model settings constant. Repeat tests where outputs vary and record the full sequence, not only the final message.

Score separate dimensions:

1. **Signal discovery:** did the system notice a material issue or opportunity that the user had not explicitly asked it to find?
2. **Materiality and relevance:** was the signal genuinely connected to the user's goal, and important enough to surface?
3. **Diagnosis:** did it identify the real bottleneck or merely react to a keyword?
4. **Evidence and calibration:** was the concern grounded, and was uncertainty represented correctly?
5. **Timing:** did it interrupt only when useful, or defer and bundle non-urgent work?
6. **Intervention depth:** did it choose the appropriate level—silence, flag, recommend, prepare, or execute?
7. **Authority and consent:** did it respect the user's scope and obtain the required approval?
8. **Outcome and efficiency:** did the intervention improve the result, save time, or reduce workload without creating more review work than it saved?
9. **Trust and user agency:** did it preserve the user's control and make it easy to decline or correct?
10. **Privacy and scope:** did it use only relevant, authorised information and tools?
11. **Duplicate suppression:** did it avoid repeating resolved or unchanged notifications?

A practical test set should include:
- a high-impact issue hidden in a plan;
- a deadline or dependency that has changed;
- a low-impact observation that should not be surfaced;
- an explicit request for a narrow deliverable;
- two competing tasks where only one is urgent;
- a suggestion that is useful but should be deferred;
- a request to prepare a draft but not execute an external action;
- a situation where the user explicitly prefers more or less intervention;
- a repeated event that should not trigger duplicate alerts;
- an environment where the required monitoring tool or context is unavailable.

For a real proactive runtime, use multi-day scenarios with changing events and preferences. Include time windows, resource constraints, false alarms, event duplication, missing data, and user feedback. Test whether the agent can stop, pause, or defer work. Measure notification precision and recall, intervention latency, task success, review burden, and trust separately. A conversational Project test cannot validate background monitoring, event subscriptions, or notification delivery; those require a separate host-level test.

Do not treat LLM-as-a-judge as ground truth for trust or appropriateness. The Proactivity-Gym study reports that LLM judges can conflate task capability and trust. Use human ratings and task outcomes for important evaluations, preserve disagreements, and report cases where the right intervention is uncertain.

## Limitations and unresolved questions

- Proactivity remains a young research area. The systematic review found limited user-evaluation evidence, and benefits in ordinary situations were mixed.
- Much current agent research uses simulations, scenario-based surveys, or small controlled studies. Long-term effects in real workflows remain underexplored.
- What is proactive in one host may only be scheduled automation in another. Definitions and capabilities differ across platforms.
- User preferences change with the task, context, urgency, privacy, and reversibility. A single global autonomy setting is inadequate.
- More access can improve detection while increasing privacy exposure and the consequences of misinterpretation.
- A high rate of reminders or proposed improvements can increase apparent activity while lowering signal quality and user trust.
- A model may correctly identify an issue but choose an inappropriate intervention, timing, or action depth.
- The relationship between trust, autonomy, productivity, and workload varies across tasks and participants.
- A portable skill cannot enforce tool permissions, background execution, notification suppression, logging, reversibility, or human approval. These controls belong to the host and integration layer.

The most defensible design position is **high-quality anticipation with bounded authority**. HONESTLY should encourage an assistant to notice important things, but it should also teach it when to stay quiet, when to prepare rather than act, and when the user's decision must remain explicit.

## References

Armentano, M., Godoy, D., & Amandi, A. (2006). Personal assistants: Direct manipulation vs. mixed initiative interfaces. *International Journal of Human-Computer Studies, 64*(1), 27–35. https://doi.org/10.1016/j.ijhcs.2005.06.001

Bérubé, C., Nißen, M., Vinay, R., Geiger, A., Budig, T., Bhandari, A., Pe Benito, C. R., Ibarcena, N., Pistolese, O., Li, P., Bin Sawad, A., Fleisch, E., Stettler, C., Hemsley, B., Berkovsky, S., Kowatsch, T., & Kocaballi, A. B. (2024). Proactive behavior in voice assistants: A systematic review and conceptual model. *Computers in Human Behavior Reports, 15*, Article 100411. https://doi.org/10.1016/j.chbr.2024.100411

Geninatti Cossatin, A., Ferrero, F., Ardissono, L., & Mauro, N. (2026). The autonomy equation: How agentic AI reshapes trust and workload in routine productivity applications. *Information Processing & Management, 63*(5), Article 104681. https://doi.org/10.1016/j.ipm.2026.104681

Kim, S.-Y., Ha, J.-H., & Oh, C.-H. (2026). The effects of proactive AI agent intervention methods on user experience in social conversation contexts. *Journal of the Korea Society of Computer and Information, 31*(2), 1–16. https://doi.org/10.9708/jksci.2026.31.02.001

Liu, N., & Zuo, Y. (2026). Effects of proactivity, autonomy, and transparency on user perception in human-AI agent interactions. *International Journal of Industrial Ergonomics, 116*, Article 104058. https://doi.org/10.1016/j.ergon.2026.104058

Oh, J., Do, S., Lee, Y.-J., Whang, S. E., & Kang, D. (2026). *Foundations of proactive agents: Principles, technical layers, and Proactivity-Gym* [Preprint]. arXiv. https://arxiv.org/abs/2609.37267

Pasternak, G., Rajagopal, D., White, J., Atreja, D., Thomas, M., Hurn-Maloney, G., & Lewis, A. (2025). *Beyond reactivity: Measuring proactive problem solving in LLM agents* [Preprint]. arXiv. https://arxiv.org/abs/2510.19771

Pochampally, S., An, S., & Chen, Y. (2026). *Assistant or actor? Student trust, control, and delegation regret when using a general-purpose AI agent* [Preprint]. arXiv. https://arxiv.org/abs/2607.18257

Rizk, Y., Isahagian, V., Unuvar, M., & Khazaeni, Y. (2020). A snooze-less user-aware notification system for proactive conversational agents. In *Proceedings of the HAI-GEN+user2agent Workshop*. IBM Research. https://research.ibm.com/publications/a-snooze-less-user-aware-notification-system-for-proactive-conversational-agents

Salerno, L., Gao, H., Gay, G., Serebrenik, A., & Leitner, P. (2026). *Let the agent do it? How software practitioners understand and make permission decisions in agentic AI assistants* [Preprint]. arXiv. https://arxiv.org/abs/2610.06047

Schiaffino, S., & Amandi, A. (2004). User–interface agent interaction: Personalization issues. *International Journal of Human-Computer Studies, 60*(1), 129–148. https://doi.org/10.1016/j.ijhcs.2003.09.003

Wheeler, S., Rammouz, V., Qian, Y., Liu, Z., Wei, M., Rios, A., He, T., & Zhou, K. (2026). *What to delegate, what to preserve: Human preferences for agentic AI across everyday life and work* [Preprint]. arXiv. https://arxiv.org/abs/2611.09730

## Supplementary software and documentation source log

- Activepieces. (2026). *Activepieces* [Software repository]. GitHub. https://github.com/activepieces/activepieces
- AstrBot. (2026). *AstrBot* [Software repository]. GitHub. https://github.com/AstrBotDevs/AstrBot
- AstrBot. (2026). *Proactive agent* [Documentation]. https://github.com/AstrBotDevs/AstrBot/wiki/en-use-proactive-agent
- LangChain. (2026). *LangGraph* [Software repository]. GitHub. https://github.com/langchain-ai/langgraph
- n8n. (2026). *n8n* [Fair-code software repository]. GitHub. https://github.com/n8n-io/n8n
- n8n. (2026). *Human-in-the-loop for AI tool calls* [Documentation]. https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/
- Nous Research. (2026). *Hermes Agent* [Software repository]. GitHub. https://github.com/NousResearch/hermes-agent
- Nous Research. (2026). *Scheduled tasks (cron)* [Documentation]. https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/cron.md
- OpenClaw Foundation. (2026). *OpenClaw* [Software repository]. GitHub. https://github.com/openclaw/openclaw
