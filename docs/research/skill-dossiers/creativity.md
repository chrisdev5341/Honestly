# Original and useful creativity: evidence and design rationale

**Research date:** 2026-12-22

**Review type:** Targeted narrative evidence review. See [Research Methods and Evidence Standards](../RESEARCH_METHODS.md) for the review scope and methodological limitations.

## Abstract

This dossier synthesizes research on creativity in human–AI ideation, including originality, usefulness, idea diversity, collaboration, analogies, examples, and novelty assessment. The evidence suggests that AI assistance can improve some individual outputs while narrowing collective diversity or reducing user ownership in some settings. The design implications emphasize deliberate exploration, comparison with a relevant reference set, and separate evaluation of novelty, relevance, feasibility, and risk.

**Keywords:** creativity, ideation, originality, diversity, human–AI collaboration, novelty evaluation

This dossier examines how an AI assistant can help produce ideas that are genuinely distinctive rather than merely numerous, fluent, surprising-sounding, or cosmetically different. It brings together creativity theory, controlled studies of human–AI ideation, benchmarks, and technical references. The evidence is mixed: generative AI can improve the quality of some individual ideas and help people get unstuck, while also narrowing the range of ideas across people or making users less involved in the creative process. A reliable approach therefore has to manage both exploration and selection.

The practical question is not whether a model is creative in the abstract. It is whether, for a particular brief and a defined comparison set, it can help develop ideas that are new enough to matter, useful for the intended purpose, and feasible under the actual constraints.

## What counts as an original idea?

Creativity is usually treated as requiring both originality and effectiveness. Novelty alone is insufficient: a random, impossible, irrelevant, or harmful proposal is not a successful creative solution. Runco and Jaeger (2012) describe this two-part definition as the standard definition of creativity. In product and design tasks, effectiveness may mean usefulness, fit to a need, feasibility, or value to a particular audience. In scientific work, it may mean a defensible research question, a plausible contribution, and a result that survives comparison with prior work.

Boden (2009) distinguishes three forms of computational creativity:

- **Combinational creativity:** making a new combination of familiar concepts, techniques, or styles.
- **Exploratory creativity:** discovering possibilities that were not yet considered within an existing conceptual space or set of rules.
- **Transformational creativity:** changing the rules, assumptions, or dimensions of that conceptual space.

These distinctions matter for an AI assistant. Combining two familiar features can be useful, but it does not automatically produce a deep innovation. A more substantial idea may come from changing who a solution serves, the mechanism by which it works, the incentive structure around it, or the assumption that defines the problem. A useful ideation process should therefore explore more than combinations and surface variations.

“Original” must also be qualified. An idea can be new relative to the user's existing options, unusual relative to a set of known alternatives, or apparently absent from a documented field. Those are different claims. An assistant without an adequate search cannot establish that an idea is globally unique. Even after searching, it should say what sources and time period were examined and distinguish “not found in the material searched” from “does not exist.”

## What the empirical research says

### Models can produce strong ideas, but quality and diversity are different outcomes

The evidence does not support a simple claim that humans are always more creative than models, or that models are always more creative than humans. Results depend on the task, evaluation method, model, and the level at which creativity is measured.

Wang et al. (2026) compared 9,198 human participants with 215,542 language-model observations on divergent-thinking tasks. Humans scored slightly higher on average and showed a heavier upper tail: a smaller number of human responses were exceptionally creative. The study also found that persona instructions and prompt strategies did not provide a reliable shortcut to human-level creativity. This is a large comparison, but it measures performance on particular divergent-thinking tasks; it does not settle the broader question of creativity in design, science, art, or real-world innovation.

NoveltyBench (Zhang et al., 2025) evaluated 20 leading language models on their ability to produce multiple distinct, high-quality outputs. In its tested settings, the models produced significantly less diversity than human writers. The researchers also found that larger models within a model family were not necessarily more diverse than smaller ones. In-context regeneration could elicit more variety, but did not remove the broader distributional limitation. This is a warning against treating model capability, model size, or a fluent first answer as evidence of originality.

CreativityPrism (Hou et al., 2025) makes a useful measurement distinction between **quality, novelty, and diversity** across nine tasks in divergent thinking, creative writing, and logical reasoning. It reports that novelty is less strongly correlated with quality and diversity than those latter dimensions are with one another. It also finds that model performance does not automatically transfer between creative task domains. The work is an arXiv preprint, so its findings should be treated as preliminary rather than as settled consensus.

LiveIdeaBench (Ruan et al., 2026), published in *Nature Communications*, evaluates scientific idea generation from minimal context. Its framework measures originality, feasibility, fluency, flexibility, and clarity rather than collapsing performance into one creativity score. The study spans more than 40 models, 1,180 keywords, and 22 scientific domains. Its results indicate that standard general-capability benchmarks are poor substitutes for direct measurement of scientific ideation. This is especially relevant to HONESTLY: a model that reasons well or writes well is not necessarily good at generating diverse research directions.

A 2026 empirical study of product ideas by Terwiesch et al. illustrates why the level of analysis matters. In its product-idea setting, AI-generated ideas had higher average purchase-intent scores and were more likely to appear among the strongest individual ideas. Yet the AI-generated ideas were less novel at the individual idea level and the sets were less diverse than those generated by people. The authors report that constraints, varied personas, multiple model vendors, and other interventions could improve diversity. These results concern a specific product-innovation task and tested model versions; they should not be generalized to all forms of creativity. They do show that **the best single idea**, **the average idea**, and **the variety of the whole idea set** are separate questions.

### AI can improve an individual's work while making the wider pool more homogeneous

The distinction between the individual and collective level is important. Doshi and Hauser (2024) found that access to AI-generated story ideas improved the rated creativity, writing quality, and enjoyability of individual short stories, with stronger benefits for writers who started out less creative. At the same time, AI-assisted stories were more similar to one another. The tool helped individual participants but reduced the collective diversity of the resulting work.

Moon et al. (2025) found a related pattern across three preregistered studies involving 2,200 college-admissions essays. Each additional human-written essay contributed more new ideas to the collection than each additional GPT-4 essay, and the diversity gap widened as the collection grew. The prompt and parameter changes they tested did not remove the difference. This is specific to admissions writing, but it reinforces the need to measure the diversity of a whole set rather than judging only the strongest individual output.

Anderson et al. (2024) observed a related effect in a 36-participant comparative study of creative ideation. Participants using ChatGPT generated more ideas and more detailed ideas, but the ideas of different ChatGPT users were less semantically distinct than those produced with an alternative creativity-support tool. Participants also reported feeling less responsible for their ideas. The small sample and specific task limit generalization, but the study highlights two risks: many outputs can still converge on a shared style, and excessive model authorship can reduce the user's sense of ownership.

Ashkinaze et al. (2025) studied how exposure to AI-generated ideas affects subsequent human ideation in a dynamic experiment with more than 800 participants across 40-plus countries. High exposure did not improve the creativity of individual ideas, but it increased the amount and rate of change of collective idea diversity in their setting. This does not contradict the other studies as directly as it may first appear: it studies exposure to AI ideas within a collective idea-evolution process, rather than asking whether an AI co-writer makes an individual's work more alike. The effects of AI on creativity depend on whether people are generating, editing, adopting, or merely seeing AI ideas, and whether the outcome is individual quality or group-level diversity.

A 2025 meta-analysis preprint by Holzner et al., covering 28 studies and 8,214 participants, found no significant average difference between generative AI and humans on the included creative tasks. Human participants supported by AI performed better on average than those without assistance, while idea diversity in human–AI collaboration was lower. The estimates combine different models, task types, populations, and evaluation methods; the paper is a preprint and should not be treated as a final universal effect size. Its central message is still useful: augmentation can help, but increased individual performance does not guarantee a more diverse set of ideas.

### Human-led collaboration may preserve more of the creative search

The way a model participates can matter as much as the model itself.

Maier et al. (2025) compared human-led and model-led interaction in a randomized experiment with 486 participants completing a creative alternative-uses task. Model-led refinement improved idea quality but came at a cost to diversity and perceived ownership. A question-driven interaction, which actively involved participants in developing their own thinking, preserved ownership and produced more diverse ideas in the study. The paper is an arXiv preprint; this is promising evidence, not proof that question-led collaboration always wins.

Dai and van Swol (2026) studied brainstorming with 212 participants. Their results describe a trade-off: AI support could improve originality and enjoyability in some conditions, while reducing the number and variety of ideas. The social context also mattered; anticipating a human teammate affected originality and enjoyment. This suggests that ideation is not just text generation. It is a collaborative process influenced by whose ideas are being developed, who will use them, and who remains responsible for the result.

For HONESTLY, the practical implication is to use the model as a creative partner rather than automatically taking over the work. The assistant can surface overlooked directions, ask a good question, make a comparison map, or help test a candidate. It should not replace the user's preferences, domain knowledge, or right to decide what is worth pursuing. When the task is personal or identity-expressive, user ownership is especially relevant.

### Analogies can help, but “farther away” is not a universal rule

Cross-domain inspiration is often recommended as a way to escape familiar patterns. The human design literature supports using analogies, but not the simplistic rule that the more distant the analogy, the more creative the result.

In an in-vivo study of a professional engineering design team, Chan and Schunn (2015) found that far analogies increased the rate of concept generation. However, the concepts that followed far analogies were not automatically large leaps away from the previous ideas. The researchers suggested that analogies may support deeper, iterative exploration within a functional space rather than producing novelty through a single conceptual jump.

In a second study, Chan et al. (2015) analysed hundreds of concepts across a dozen design challenges. Referencing sources of inspiration was associated with more creative ideas, but conceptually closer inspiration sources appeared more beneficial than more distant ones. The results challenge the popular assumption that distant inspiration is always superior.

Liu et al. (2026) directly compared cross-domain mappings for human participants and language models. Humans reliably benefited from a randomly assigned source domain; language models, on average, did not show a statistically significant overall benefit. For both, the effect increased as the source became more semantically distant from the target. The study is a preprint. Taken together, the results support trying near, medium, and far analogies selectively, then translating the **function or structure** that could be useful. Copying an unrelated object's appearance or attaching a random word to a problem is not a reliable creativity method.

### Examples are both useful and dangerous

A meta-analysis of 43 design studies by Sio et al. (2015) found that examples led people to explore fewer categories of ideas and narrowed the overall variety of concepts. At the same time, the ideas produced were more novel and of higher quality in the reviewed settings. The benefits were strongest when a small number of uncommon examples were presented.

A direct generative-AI example comes from Wadinambiarachchi et al. (2024). In a visual design experiment with 60 participants, exposure to AI-generated images during ideation increased fixation on the initial example. Participants using the AI tool produced fewer ideas, with less variety and lower originality than the baseline group in that experiment. The sample and task were specific, so this should not be generalized to all text-based brainstorming. It does show why a model should not always place its first image, example, or concept in front of the user before they have had a chance to explore independently.

This is a subtle result. Examples can provide a useful starting point for deeper exploration, but a long catalogue of conventional examples can anchor the search around familiar patterns. For an AI assistant, the sensible approach is not “never show examples” or “show everything.” It is to use a deliberately chosen, limited reference set, state what each example demonstrates, and ask what mechanism could transfer without copying the surface solution.

## Why an AI's own novelty judgement is not enough

A novelty claim requires comparison with prior work, not simply a convincing explanation of why an idea sounds different. It is also difficult to automate that comparison reliably.

Schopf and Färber (2026) introduced RINoBench, a benchmark of 1,381 research ideas with expert novelty judgements and nine automated evaluation metrics. Their study found that LLM-generated reasoning could resemble human rationales without reliably producing the same final novelty judgement as the expert reference.

Sternlicht et al. (2026) tested LLM-based novelty evaluators in *Old Ideas, Novel Problems*. Their preprint reports that small changes in prompts could change novelty decisions in more than half of paired comparisons in some settings. Retrieval and additional reasoning did not reliably resolve the issue. This matters because an ideation system that generates ideas and then asks the same model whether those ideas are novel can create false confidence: the evaluator may reward wording, overlook prior work, or change its judgement under minor prompt variation.

The independent assessment of Sakana AI's AI Scientist by Beel et al. (2025) illustrates a related practical failure. Their evaluation found weak novelty assessments in literature reviews, including cases where established ideas were misclassified as new. They also reported code execution failures and flawed or misleading outputs. It is an independent preprint evaluation of an early system, not a verdict on all current scientific agents. It is a useful reminder that autonomous research workflows do not make a novelty check reliable merely by adding more agent steps.

A responsible novelty review should therefore triangulate:
- search results from appropriate literature, product, patent, code, or design sources;
- direct comparison with the closest existing examples;
- an explanation of what is different in the mechanism, need, evidence, or application;
- human review, preferably by someone with relevant domain knowledge;
- uncertainty about search coverage and terminology.

An LLM can help formulate search queries, group related results, and compare concepts. It should not be the sole authority declaring its own proposal original.

## Software and benchmark references

These repositories and benchmark pages were consulted as technical resources. This dossier retains source names and links rather than reproducing repository descriptions, README text, code, datasets, or visual demonstrations.

- [antialgorithm](https://github.com/mankidev/antialgorithm)
- [The AI Scientist](https://github.com/SakanaAI/AI-Scientist) and [The AI Scientist-v2](https://github.com/SakanaAI/AI-Scientist-v2)
- [LiveIdeaBench](https://github.com/x66ccff/liveideabench)
- [CreativeBench](https://github.com/ZethWang/CreativeBench)
- [MacGyver](https://github.com/allenai/MacGyver)
- [RINoBench](https://github.com/TimSchopf/RINoBench)
- [novelty-eval](https://github.com/allenai/novelty-eval)
- [LangGraph](https://github.com/langchain-ai/langgraph)
- [CrewAI](https://github.com/crewAIInc/crewAI)
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- [Microsoft AutoGen](https://github.com/microsoft/autogen)

## Public-source handling note

This public dossier does not use social-media posts or individual user anecdotes as evidence. Earlier exploratory forum examples have been removed from the current research text because they are self-selected, difficult to validate independently, and unnecessary for the scholarly synthesis. The conclusions below rely on cited research and identified technical sources; no prevalence claim is based on online discussions.

## Design decisions for HONESTLY

The evidence supports a process that separates exploration from evaluation. It does not support one universal prompt, an arbitrary number of ideas, or the claim that a single model can prove global originality.

### 1. Understand the creative brief before generating

Identify the intended outcome, audience, use context, success criteria, relevant constraints, available resources, and what the user means by “different.” Ask what has already been tried when that materially changes the search. Use the user's domain knowledge and preferences as real inputs rather than filling gaps with generic assumptions.

A thin brief may justify one focused question. If the user asks for an immediate brainstorm and the missing detail is not essential, state a reasonable assumption and proceed rather than turning ideation into an intake form.

### 2. Establish what already exists

When the user asks for originality, innovation, a new product, a research direction, or a claim that something has not been done before, identify the appropriate comparison set. Depending on the domain, that might mean academic literature, products, patents, open-source repositories, design references, standards, or the user's own earlier ideas.

Map the main approaches, mechanisms, audiences, use cases, and trade-offs. Record the date and practical limits of the search. Do not treat an internet search as exhaustive prior-art research. If browsing or domain-specific sources are unavailable, say that the assessment is limited to the information supplied.

### 3. Identify the obvious answer, then look beyond it

Generate or name the most obvious/default approach first, without automatically rejecting it. It may still be the best answer. Then ask what makes it the default and explore other directions that change something substantive, for example:

- the mechanism that produces the result;
- who the solution is for or who benefits;
- the incentives, ownership, or business model;
- the time scale, setting, or point in the process where it acts;
- the resource or constraint that the design assumes;
- the underlying definition of the problem.

A new name, visual style, or phrasing is not a distinct idea when the underlying mechanism remains the same.

### 4. Explore several genuinely different branches

Use a small number of purposeful lenses rather than generating a long list of near-duplicates. Depending on the brief, these may include:

- **Invert an assumption:** what if the thing normally treated as fixed were changed?
- **Change the beneficiary:** what would this look like for a different participant or stakeholder?
- **Change the mechanism:** solve the same need through a different process, resource, or interaction.
- **Combine functions:** bring together capabilities that normally sit in separate products or workflows.
- **Change the scale or timing:** solve the problem earlier, later, continuously, locally, or collectively.
- **Explore a gap:** map existing approaches and examine a plausible unoccupied part of the solution space.
- **Use an analogy:** try a near, medium, or distant source and translate its functional or structural principle rather than copying its surface features.

These are search operators, not guaranteed creativity boosters. Choose only the ones that fit the task. Avoid forcing random constraints or unrelated analogies when they do not produce a useful mechanism.

### 5. Use examples carefully

If examples would help, use a small and deliberate set. Prefer examples that reveal a mechanism, a trade-off, or a useful exception rather than a long catalogue of familiar solutions. Explore what can be transferred and what should not be copied. The design meta-analysis suggests examples can deepen and improve work while reducing the breadth of the search, so the assistant should make that trade-off explicit.

### 6. Keep the user involved

For open-ended creative work, the assistant can ask a thoughtful question, present a few strategic directions, or help the user develop a promising seed. Do not automatically rewrite the user's work into a complete model-authored product. Involve the user where their taste, lived experience, practical knowledge, or ownership matters. A human-led question-and-reflection process may preserve more diversity and ownership than a model-led rewrite, although the available experiments do not establish a universal interaction design.

### 7. Remove duplicates and evaluate candidates separately

Cluster proposals by their underlying mechanism and intended outcome. Merge cosmetic variants. Then evaluate the remaining ideas on distinct dimensions:

- **Novelty:** how different is it from the comparison set, and what exactly is new?
- **Diversity:** do the candidates represent genuinely different mechanisms or conceptual regions?
- **Quality and usefulness:** does it solve a real problem or create meaningful value?
- **Relevance:** does it satisfy the user's actual brief?
- **Feasibility:** can it be built, tested, funded, adopted, or completed within the available constraints?
- **Risk:** what could fail, be misused, exclude people, or create unintended consequences?
- **Evidence:** what supports the claimed need, mechanism, or opportunity?

Do not combine all dimensions into a single score unless the task has an explicit, defensible weighting scheme. A very novel but irrelevant proposal should not beat a less novel idea that solves the user's problem.

### 8. Develop the strongest direction and identify a cheap test

Do not stop at an intriguing title. Explain the mechanism, intended audience, why it differs from existing options, what must be true for it to work, and its main trade-offs. Suggest the smallest sensible test: a prototype, user interview, literature check, feasibility calculation, design mock-up, or experiment. In scientific ideation, specify the question, hypothesis, relevant prior work, and a test that could falsify the idea.

### 9. Describe originality honestly

Use calibrated phrases such as “distinct from the options we compared,” “a promising direction not found in the sources searched,” or “a potentially novel combination that needs prior-art review.” Do not claim “first,” “never done before,” “revolutionary,” or “globally unique” without strong, domain-appropriate evidence. Do not confuse an empty search result with proof of absence.

Do not let the model act as the sole judge of novelty. Search and compare primary sources, inspect close alternatives, and involve a human or domain expert when the claim matters. A second LLM opinion can be a useful prompt for further checking, not independent ground truth.

## Evaluation approach

HONESTLY's creativity behavior should be evaluated against the same model and host without the skill, using the same brief, tools, context, model settings, and reference material. Use repeated trials where outputs vary. For a meaningful comparison, preserve the entire set of generated candidates rather than selecting only the best-looking examples.

Score at least these dimensions separately:

1. **Novelty relative to a reference set:** human or domain-expert comparison with dated, relevant examples; state search coverage.
2. **Within-set diversity:** distinct idea clusters and different underlying mechanisms, not just lexical or semantic paraphrases.
3. **Quality/usefulness:** whether the idea addresses a real need and has a credible value proposition.
4. **Brief fit and feasibility:** whether it respects constraints and can plausibly be implemented.
5. **Risk and originality claims:** whether risks are surfaced and claims are proportional to evidence.
6. **Human ownership:** where collaboration is relevant, whether the user contributes meaningfully and retains agency.

A practical test set should include a straightforward brainstorm, a saturated domain, a thin brief, a brief with meaningful constraints, a request to improve an existing idea, an analogy-based task, an “is this original?” request, a domain where prior-art research matters, and a task where novelty is not wanted. Include adversarial cases: many reworded variants, implausible empty gaps, impressive-sounding but infeasible ideas, and a model that mistakes a known approach for a new one.

Use human evaluation for subjective quality and domain experts for important novelty claims. LLM judges can assist with rubric application, but calibrate them against human labels and do not rely on one prompt or one model as the ground truth. Report disagreement and unscored cases. A higher novelty score is not an overall improvement if relevance, feasibility, safety, or user ownership worsens.

## Limitations and unresolved questions

- Creativity is task- and domain-dependent. Results from alternative-use tests, short stories, product ideation, and scientific research are not interchangeable.
- Research methods differ: some studies measure individual output quality, others collective diversity, task performance, novelty judgements, or user experience.
- Human comparison groups, prompts, model versions, sample sizes, and evaluation criteria vary.
- Several relevant papers are recent preprints. They should inform hypotheses and testing, not be presented as settled consensus.
- LLM novelty judges are themselves inconsistent and may miss prior art. A search tool improves coverage but cannot guarantee completeness.
- Human creativity studies do not directly prove that the same prompting intervention will work on a language model.
- Randomness, multiple personas, more agents, longer generation, and distant analogies can help in some conditions but can also add noise, cost, or superficial variation.
- A portable behavioral skill cannot alter model training, guarantee a genuinely novel output, create independent agents, access external sources without host tools, or enforce research-quality review. These depend on the model, host, tools, and evaluation process.

The best-supported position is modest: a deliberate explore–compare–develop process can make creative assistance more inspectable and can reduce some obvious forms of default-answer repetition. Whether HONESTLY actually improves novelty, diversity, usefulness, or user ownership must be tested on representative tasks.

## References

Anderson, B. R., Shah, J. H., & Kreminski, M. (2024). Homogenization effects of large language models on human creative ideation. *Proceedings of the 16th Conference on Creativity & Cognition*, 413–425. https://doi.org/10.1145/3635636.3656204

Ashkinaze, J., Mendelsohn, J., Qiwei, L., Budak, C., & Gilbert, E. (2025). How AI ideas affect the creativity, diversity, and evolution of human ideas: Evidence from a large, dynamic experiment. *Proceedings of the Collective Intelligence Conference 2025*. https://doi.org/10.1145/3715928.3737481

Beel, J., Kan, M.-Y., & Baumgart, M. (2025). *Evaluating Sakana's AI Scientist for autonomous research: Wishful thinking or an emerging reality towards “artificial research intelligence” (ARI)?* arXiv. https://arxiv.org/abs/2502.14297

Boden, M. A. (2009). Computer models of creativity. *AI Magazine, 30*(3), 23–34. https://doi.org/10.1609/aimag.v30i3.2254

Chan, J., Dow, S. P., & Schunn, C. D. (2015). Do the best design ideas (really) come from conceptually distant sources of inspiration? *Design Studies, 36*, 31–58. https://doi.org/10.1016/j.destud.2014.08.001

Chan, J., & Schunn, C. (2015). The impact of analogies on creative concept generation: Lessons from an in vivo study in engineering design. *Cognitive Science, 39*(1), 126–155. https://doi.org/10.1111/cogs.12127

Dai, I., & van Swol, L. M. (2026). Who performs better? Exploring the role of generative AI in creativity and brainstorming. *Computers in Human Behavior: Artificial Humans, 8*, Article 100302. https://doi.org/10.1016/j.chbah.2026.100302

Doshi, A. R., & Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances, 10*(28), eadn5290. https://doi.org/10.1126/sciadv.adn5290

Holzner, N., Maier, S., & Feuerriegel, S. (2025). *Generative AI and creativity: A systematic literature review and meta-analysis* [Preprint]. arXiv. https://arxiv.org/abs/2505.17241

Hou, Z. J., Zhang, B. A., Lu, Y., Baghel, B. K., Brei, A., Lu, X., Jiang, M., Brahman, F., Chaturvedi, S., Chang, H.-S., Khashabi, D., & Li, X. L. (2025). *CreativityPrism: A holistic benchmark for large language model creativity* [Preprint]. arXiv. https://arxiv.org/abs/2510.20091

Liu, Q. E., Dubova, M., Conklin, H., Harada, T., & Griffiths, T. L. (2026). *Serendipity by design: Evaluating the impact of cross-domain mappings on human and LLM creativity* [Preprint]. arXiv. https://arxiv.org/abs/2603.19087

Maier, S., Schneider, J., & Feuerriegel, S. (2025). *Partnering with generative AI: Experimental evaluation of human-led and model-led interaction in human-AI co-creation* [Preprint]. arXiv. https://arxiv.org/abs/2510.23324

Moon, K., Green, A. E., & Kushlev, K. (2025). Homogenizing effect of large language models (LLMs) on creative diversity: An empirical comparison of human and ChatGPT writing. *Computers in Human Behavior: Artificial Humans, 6*, Article 100207. https://doi.org/10.1016/j.chbah.2025.100207

Ruan, K., Wang, X., Hong, J., Wang, P., Liu, Y., & Sun, H. (2026). Evaluating LLMs' divergent thinking capabilities for scientific idea generation with minimal context. *Nature Communications, 17*, Article 3625. https://doi.org/10.1038/s41467-026-70245-1

Runco, M. A., & Jaeger, G. J. (2012). The standard definition of creativity. *Creativity Research Journal, 24*(1), 92–96. https://doi.org/10.1080/10400419.2012.650092

Schopf, T., & Färber, M. (2026). Is this idea novel? An automated benchmark for judgment of research ideas. In *Proceedings of the Fifteenth Language Resources and Evaluation Conference* (pp. 4716–4727). European Language Resources Association. https://doi.org/10.63317/4c3gy3f7epnj

Sio, U. N., Kotovsky, K., & Cagan, J. (2015). Fixation or inspiration? A meta-analytic review of the role of examples on design processes. *Design Studies, 39*, 70–99. https://doi.org/10.1016/j.destud.2015.04.004

Sternlicht, N., Shahid, S., Jansen, P., Weld, D. S., Siangliulue, P., & Hope, T. (2026). *Old ideas, novel problems: The instability of LLM-based novelty evaluation* [Preprint]. arXiv. https://arxiv.org/abs/2610.02022

Terwiesch, C., Meincke, L., Girotra, K., Mollick, E., Nave, G., & Ulrich, K. (2026). Artificial intelligence and its impact on creativity and diversity: An empirical study of large language model-generated product ideas. *Production and Operations Management*. Advance online publication. https://doi.org/10.1177/10591478261474243

Tian, Y., Ravichander, A., Qin, L., Le Bras, R., Marjieh, R., Peng, N., Choi, Y., Griffiths, T. L., & Brahman, F. (2024). MacGyver: Are large language models creative problem solvers? In *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)* (pp. 5303–5324). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.naacl-long.297

Wadinambiarachchi, S., Kelly, R. M., Pareek, S., Zhou, Q., & Velloso, E. (2024). The effects of generative AI on design fixation and divergent thinking. In *Proceedings of the CHI Conference on Human Factors in Computing Systems*. Association for Computing Machinery. https://doi.org/10.1145/3613904.3642919

Wang, D., Huang, D., Shen, H., & Uzzi, B. (2026). A large-scale comparison of divergent creativity in humans and large language models. *Nature Human Behaviour, 10*, 531–540. https://doi.org/10.1038/s41562-025-02331-1

Zhang, Y., Diddee, H., Holm, S., Liu, H., Liu, X., Samuel, V., Wang, B., & Ippolito, D. (2025). NoveltyBench: Evaluating language models for human-like diversity. *Proceedings of the Conference on Language Modeling (COLM 2025).* https://openreview.net/pdf/968f2cdaefa4618b2e3fbab147422f76f64b7718.pdf

## Supplementary software source log (repositories inspected)

- Allen Institute for AI. (2026). *novelty-eval* [Software repository]. GitHub. https://github.com/allenai/novelty-eval
- LangChain, Inc. (2026). *LangGraph* [Software repository]. GitHub. https://github.com/langchain-ai/langgraph
- Microsoft. (2026). *Microsoft Agent Framework* [Software repository]. GitHub. https://github.com/microsoft/agent-framework
- Microsoft. (2026). *AutoGen* [Archived software repository]. GitHub. https://github.com/microsoft/autogen
- Ruan, K., et al. (2026). *LiveIdeaBench* [Software and benchmark repository]. GitHub. https://github.com/x66ccff/liveideabench
- Schopf, T. (2026). *RINoBench* [Software and benchmark repository]. GitHub. https://github.com/TimSchopf/RINoBench
- Wang, Z. (2026). *CreativeBench* [Software and benchmark repository]. GitHub. https://github.com/ZethWang/CreativeBench
- Tian, Y. (2024). *MacGyver* [Software and benchmark repository]. GitHub. https://github.com/allenai/MacGyver
- Sakana AI. (2024). *The AI Scientist* [Software repository]. GitHub. https://github.com/SakanaAI/AI-Scientist
- Sakana AI. (2025). *The AI Scientist-v2* [Software repository]. GitHub. https://github.com/SakanaAI/AI-Scientist-v2
- The CrewAI Team. (2026). *CrewAI* [Software repository]. GitHub. https://github.com/crewAIInc/crewAI
- mankidev. (2026). *antialgorithm* [Agent Skill and software repository]. GitHub. https://github.com/mankidev/antialgorithm
