# Language Under Constraint: A Post-Chomskyan Theory for the LLM Era

## The proposal

Large language models expand the range of learners available for experimental comparison. Their relevance to the debate concerns the constraints under which learners acquire linguistic structure.

Language acquisition can be studied as a constrained learnability problem. A learner encounters a finite, structured stream of experience. Memory, architecture, perception, representational capacities, objectives, attention and developmental history shape the learner's response to that experience. The scientific task is to determine which constraints on the learner and input are necessary for productive human linguistic generalization.

Predictive learning can produce substantial linguistic structure under particular training conditions. Its success depends on inductive bias and often on large amounts of data. Model failures can be systematic, and the representations and developmental trajectories of models may differ from those of humans. Formal linguistic competence can also diverge from grounded, goal-directed language use.

The proposed research program retains the generative question of how finite experience yields structured, productive competence. It asks how explicit comparisons among learners can test claims about what particular inputs and learning assumptions permit.

A genuinely post-Chomskyan program should therefore preserve one of generative linguistics' deepest questions—**how finite experience yields structured, productive competence**—while replacing broad impossibility claims and binary nature-versus-statistics arguments with explicit competitions among learners.

This is not a manifesto for abandoning theory in favor of benchmarks. It is a proposal for making theory more falsifiable.

## What “post-Chomskyan” means here

Here, the term describes a proposed methodological change within a debate shaped by generative linguistics. Chomsky's program changed substantially from early transformational grammar through Principles and Parameters and Minimalism. The meaning of “Universal Grammar” therefore depends on the period and formulation under discussion.

The proposed change is methodological.

A post-Chomskyan theory should reject three habits:

1. **Innateness by incredulity.** A structure should not be declared unlearnable merely because no obvious surface cue explains it.
2. **Statistical triumphalism.** A model should not be declared a theory of human acquisition merely because it achieves high predictive accuracy after enormous training.
3. **Benchmark substitution.** Success on generic NLP tasks should not stand in for reproducing the particular generalizations, error patterns, data efficiency, and developmental constraints that a linguistic theory is supposed to explain.

In their place, the field can use a more demanding principle:

> A proposed linguistic constraint earns explanatory weight when removing or weakening it makes human-like acquisition fail across realistic inputs and credible competing learners.

The inverse matters too:

> A proposed innate constraint loses explanatory weight when diverse, relatively general learners repeatedly acquire the target generalization from realistic experience without it.

This makes computational learning evidence symmetrical. Models are not machines for proving empiricism. They are experimental adversaries for any necessity claim.

## Four levels that language theory should keep separate

A major source of confusion is the tendency to ask one model to answer every question about language at once. A more disciplined theory separates at least four levels.

### 1. Learnability

**What can be acquired from what experience by what learner?**

This is the level most directly transformed by modern language modeling. A learnability claim specifies the input, learner, target phenomenon, and success criterion. It can be tested by changing one component while holding the others fixed.

Questions at this level include:

- Can a learner infer filler-gap dependencies from realistic exposure?
- What data support island sensitivity?
- Which aspects of morphology emerge under a given tokenization?
- Does a learner prefer humanly possible structures over carefully controlled impossible alternatives?
- How much experience is required before the generalization appears?

Poverty-of-the-stimulus arguments can be evaluated at this level.

### 2. Representation

**What internal structure supports the acquired behavior?**

Two learners can reach similar outputs through very different representations. A model that passes grammaticality tests may encode hierarchical structure, shallow distributional shortcuts, memorized templates, or some mixture.

A linguistic theory should therefore ask not only whether behavior is correct, but whether the internal organization supports the same kinds of generalization under intervention. Useful tests include representation probing, causal interventions, ablations, novel lexical substitutions, structural recombination, and out-of-distribution evaluation.

This distinction limits inferences from observed performance to underlying mechanisms.

### 3. Use and performance

**How is linguistic knowledge expressed under finite memory, attention, processing time, task demands, and noise?**

Human speakers know constructions they sometimes fail to process or produce correctly. A useful cognitive theory needs a story about those divergences. Neural models also have context limits, decoding procedures, interference, and task-sensitive errors, but these need not correspond to human performance constraints.

The competence-performance distinction therefore should be treated as an empirical decomposition rather than a slogan. Researchers can ask which model errors arise from representation, which from processing, and which resemble human resource limitations.

### 4. Grounding and functional competence

**How does language connect to perception, action, world knowledge, social inference, goals, and shared situations?**

Kyle Mahowald and colleagues' distinction between formal and functional linguistic competence is useful here. A model can become highly competent at linguistic form without thereby possessing the full machinery required for human language use in the world.

Claims about grounding require explicit tests in evaluations of text-based models. It should be decomposed experimentally: reference, perceptual categories, action consequences, speaker intentions, common ground, social prediction, causal world models, and interaction can each be tested.

These four levels interact, but collapsing them produces bad arguments. A model's failure at grounded reasoning does not erase evidence about syntactic learnability. Its syntactic success does not establish a theory of human thought.

## The central unit: a learner-input-target triple

The basic object of the theory is not “language” in the abstract. It is a **learner-input-target triple**:

\[
(L, D, T)
\]

where:

- \(L\) is a learner with specified architecture, memory, objective, and inductive biases;
- \(D\) is the learner's experience, including amount, distribution, modality, ordering, and social context;
- \(T\) is a target human generalization or developmental pattern.

The central empirical question is whether training \(L\) on \(D\) yields behavior matching \(T\).

This formulation makes the assumptions of competing claims explicit. Statements such as “children could not learn this from experience” or “Transformers learn syntax from data” are incomplete until the relevant \(L\), \(D\), and \(T\) are specified.

The same target can then be tested across a family of learners:

\[
L_1, L_2, \ldots, L_n
\]

and a family of input regimes:

\[
D_1, D_2, \ldots, D_m.
\]

The resulting **learnability surface** maps the combinations that produce the human generalization, the data they require, the errors they make, and the counterfactual patterns they also learn.

A structural prior becomes scientifically interesting when it changes that surface in a way that aligns with humans.

## Architecture is bias

Claims that a learner acquired a pattern from “data alone” require a specification of the learner's prior assumptions.

No learner encounters data alone. A Transformer imposes a computational form. A recurrent network imposes another. A child arrives with a body, sensory systems, memory capacities, attention, motivation, social orientation, and a developmental trajectory. Even a simple Bayesian learner has a hypothesis space and prior.

The dispute concerns **how much of the relevant bias must be specifically linguistic**.

Several possibilities should be placed in competition:

- rich language-specific structural constraints;
- weak language-specific priors combined with strong general sequence-learning biases;
- domain-general hierarchy or memory constraints;
- perceptual and motor structure that indirectly favors linguistic regularities;
- social-pragmatic biases toward communicative interpretations;
- architectural biases emerging from efficient prediction or compression;
- combinations of these.

This formulation allows competing accounts to specify their assumptions. Generative accounts can specify which constraints are innate, while statistical accounts can state the architectural assumptions behind their claims of generality.

## Developmental realism is part of the theory

Grammatical English production alone provides a limited basis for comparing a model trained on a trillion tokens with a child exposed to years of multimodal social interaction.

The BabyLM research program is important because it treats **sample efficiency** as a first-class scientific variable. The 2024 challenge included 10-million-word and 100-million-word text tracks and a 100-million-word multimodal track. These budgets do not reproduce the full developmental setting. Constraining data increases the importance of architecture, objectives, data composition, and learning strategy in explaining performance.

A post-Chomskyan program should push this further. Developmental realism has several dimensions:

### Quantity

How many words, utterances, interactions, or hours of experience are available before the human target behavior appears?

### Distribution

Children do not receive a uniform sample of the web. Their input is concentrated in recurring speakers, environments, constructions, routines, and communicative needs.

### Order

Experience arrives through time. A model that succeeds only when late, complex structures are mixed into training from the beginning may be learning under a developmental regime unlike the human one.

### Modality

Children hear prosody, see gestures and objects, track gaze, act on the world, and participate in shared situations. Text-only corpora strip away information that might either simplify or complicate acquisition.

### Interaction

Human learners can alter their future input by attending, responding, asking, imitating, and acting. Their data distribution is partly endogenous.

Developmental studies illustrate why the composition of input matters. Rowe's longitudinal study associated features of caregiver speech with later vocabulary after accounting for several covariates. Yu and Smith observed word learning during visually selective moments in parent-child play. Kuhl and colleagues found phonetic learning after live Mandarin exposure in their infant experiments, with no corresponding effect for their recorded conditions. These findings concern particular tasks and ages. They do not establish the input needed for syntactic acquisition. [Rowe](https://doi.org/10.1111/j.1467-8624.2012.01805.x), [Yu and Smith](https://doi.org/10.1016/j.cognition.2012.06.016), [Kuhl and colleagues](https://doi.org/10.1073/pnas.1532872100).

A computational theory can incorporate these dimensions incrementally. Greater realism can change the kinds of evidence available without increasing their quantity. Sometimes additional modalities reduce ambiguity and make learning easier; sometimes they impose new integration problems. The effects of additional modalities therefore require empirical study.

## The evidence can support richer innateness

A post-Chomskyan program should be designed so that a strong innateness result is possible.

Suppose researchers identify a human generalization that emerges reliably and early. They construct developmentally realistic corpora containing the evidence plausibly available to learners. A broad family of high-capacity, domain-general learners repeatedly fails. Adding more generic capacity does not help. Enlarging the corpus within realistic bounds does not help. But introducing a specific structural prior causes rapid, human-like acquisition while also improving the learner's rejection of impossible alternatives.

Such a result would support the proposed prior.

The conclusion would be stronger than an argument from intuition because competing learners had been allowed to try.

Nur Lan, Emmanuel Chemla, and Roni Katzir's 2026 work on parasitic gaps and across-the-board movement illustrates the shape of such an argument. Their current networks fail on important parts of wh-movement under natural training conditions, while enrichment of the relevant evidence improves performance. They treat the result as tentative because the failure may reflect limitations of the learner rather than the input. The post-Chomskyan response is to test whether the result persists with stronger competing learners.

A theory gains support when its predictions survive experiments designed to distinguish it from competing accounts.

## The evidence can also dissolve proposed innate structure

The reverse path is equally important.

Wilcox, Futrell, and Levy's work on filler-gap dependencies and island constraints shows that autoregressive models can acquire nontrivial hierarchical behavior from exposure, weakening a poverty-of-the-stimulus argument for that particular structure. If such successes replicate across architectures, child-scale data regimes, languages, and stronger diagnostics, the explanatory burden on a rich innate constraint should decline.

This does not imply a blank slate. The successful learner has biases. But the location of explanation moves. What once appeared to require a language-specific prohibition may instead emerge from more general properties of prediction, memory, representation, or distribution.

The theory should then be simplified by removing constraints that no longer contribute to the explanation.

A good post-Chomskyan theory should be willing to become **less innate** or **more innate** phenomenon by phenomenon.

## Possible languages as a ranking problem

Generative linguistics has long asked why human languages occupy only a restricted region of the space of logically possible communication systems. LLMs create a new way to operationalize that question.

Instead of demanding that a learner assign a binary label—possible or impossible—the theory can study a **learnability ranking**. Given synthetic languages controlled for superficial complexity, how rapidly does the learner acquire each one? How much data does it require? How robustly does it generalize? Does the ranking correlate with human typological plausibility?

Kallini and colleagues' 2024 impossible-language experiments are an early example of this approach: GPT-2-small models found several manipulated languages harder to learn than English. Tim Hunter's subsequent criticism is equally important. The WORDHOP and NOHOP comparison changes both the counting rule and the distance between the verb and its marker. The lesson is not that the experiment failed; it is that the possible-language problem now has experimental design criteria.

A stronger program would require:

- multiple independently motivated impossible-language transformations;
- controls for description length and statistical complexity;
- different architectures and tokenizations;
- human artificial-language learning where feasible;
- held-out structural generalization rather than training loss alone;
- preregistered predictions about which systems should be easy or hard;
- replication across natural languages.

The target is not to rediscover a traditional Universal Grammar by neural network. It is to identify which constraints repeatedly emerge as necessary to reproduce the shape of the human language space.

## Representation should be tested causally

Behavioral benchmarks alone are too permissive. A model can produce the expected answer through a mechanism that differs from the one proposed.

A stronger linguistic model should survive **causal representation tests**. Researchers can intervene on internal states, remove heads or pathways, alter memory, substitute lexical items, scramble irrelevant cues, and construct minimal pairs designed to destroy surface heuristics while preserving structure.

Theoretical concepts such as dependency, constituent, feature, agreement, reference, and scope should earn their place by supporting interventions and predictions, not merely by being recoverable from a linear probe after training.

This creates a productive exchange between symbolic linguistic theory and neural modeling. Linguistic categories propose candidate causal abstractions; models provide systems in which those abstractions can be searched for and manipulated.

The goal is to identify representations with **causal explanatory leverage** and test whether they support the proposed linguistic abstractions.

## Human-model convergence is stronger evidence than model success

A model becomes more informative about human language when several dimensions converge at once.

A useful hierarchy of evidence is:

| Evidence | What it supports |
| --- | --- |
| High next-token or benchmark performance | the model predicts the evaluated data well |
| Correct novel structural generalization | the model learned something beyond local memorization |
| Success under realistic data limits | the input may contain enough information for that learner |
| Human-like learning curve | acquisition difficulty may be similarly ordered |
| Human-like error profile | learner limitations may overlap |
| Human-like impossible-language selectivity | inductive biases may align |
| Causally similar internal representations | mechanism may overlap more deeply |
| Cross-linguistic and developmental replication | explanation is less likely to be English- or benchmark-specific |

No single form of evidence establishes cognitive similarity. The strength of the claim should reflect the degree of convergence.

This prevents the word *human-like* from doing unlimited work.

## Formal competence should be allowed to stand on its own

A recurring mistake in arguments about LLMs is to treat language as invalid unless it comes bundled with a complete theory of thought.

Mahowald and colleagues' distinction between formal and functional linguistic competence gives a cleaner architecture for theory. A system may model syntax, morphology, lexical relationships, and combinatorial semantics impressively while remaining weak at persistent world models, social reasoning, perception, or action.

For linguistic science, the distinction permits separate investigation of these capacities.

The post-Chomskyan program should therefore resist two temptations:

- **inflation:** claiming that formal linguistic success proves understanding, agency, or general intelligence;
- **deflation:** claiming that imperfect grounding makes formal linguistic success theoretically irrelevant.

Text-only language models can answer questions about the learnability and representation of linguistic form. Grounded multimodal and interactive systems can answer additional questions about how those forms connect to the world.

The models should be judged against the level they are being asked to explain.

## A concrete experimental protocol

The constructive program can be expressed as a repeatable research cycle.

### Step 1: choose a target phenomenon

Define a human generalization narrowly enough to test: a syntactic dependency, morphological pattern, semantic inference, pragmatic expectation, phonological restriction, or developmental error.

### Step 2: characterize human behavior

Measure judgments, production, comprehension, learning age, variability, and characteristic errors rather than relying on an idealized rule alone.

### Step 3: construct realistic input regimes

Estimate what relevant evidence is available to learners. Include alternative corpora with different assumptions about quantity, distribution, modality, and developmental order.

### Step 4: specify competing learner families

Use learners that differ in the bias under dispute. Do not compare a richly engineered neural architecture with an imaginary blank slate.

### Step 5: predeclare diagnostic predictions

Specify what each theoretical position predicts before training. A benchmark becomes much more probative when it can distinguish hypotheses rather than simply rank systems.

### Step 6: train and evaluate out of distribution

Test novel lexical items, structural recombinations, rare environments, and counterfactual constructions. Include possible and impossible alternatives.

### Step 7: intervene on representations

Use ablations and causal manipulations to determine which internal mechanisms support the behavior.

### Step 8: compare data efficiency and learning trajectory

Ask not only whether the final model succeeds but when, with how much evidence, and in what order.

### Step 9: update the theory

If generic learners succeed robustly, reduce the weight assigned to rich domain-specific prior structure. If they fail robustly and a targeted prior repairs the failure, increase it.

### Step 10: replicate across languages and modalities

A theory of human language should not depend on one English benchmark or one model family.

Repeating this cycle allows results to accumulate across studies. It makes theoretical change cumulative.

## What happens to explanatory adequacy?

Chomsky's distinction between descriptive and explanatory adequacy should not be thrown away. It should be computationally sharpened.

A system that predicts observed sentences may be descriptively impressive without explaining why a human learner converges on one grammar rather than countless alternatives. The post-Chomskyan answer is not that prediction itself equals explanation. It is that **a learning system becomes explanatory when its priors, input, and learning dynamics jointly account for human convergence**.

Explanatory adequacy can therefore be decomposed into questions:

- Why does this learner prefer the attested generalization?
- Which alternatives does it reject?
- What information in the input drives the transition?
- Which prior biases are indispensable?
- Why does acquisition occur at roughly the observed data scale?
- Why do the learner's errors resemble or differ from human errors?
- Does the account generalize cross-linguistically?

A neural system that answers those questions may be explanatorily useful even if it does not look like a traditional grammar. A formal grammar that cannot survive realistic learnability tests may be descriptively elegant without explaining acquisition.

The same evidentiary standard should apply to neural and formal accounts.

## What happens to Universal Grammar?

Universal Grammar can be treated as a hypothesis space of proposed constraints.

At the richest end, human language acquisition may require highly specific structural priors. At the leanest end, much apparent linguistic specificity may emerge from general learning architecture, memory, perception, communication, and the statistical structure of human languages. The empirical program should locate different phenomena along that continuum.

This may produce a **mosaic theory of innateness**:

- some constraints arise from domain-general computation;
- some from perceptual or memory limits;
- some from communicative pressures;
- some from historically accumulated properties of languages adapted to learners;
- some may still require language-specific biological structure.

There is no scientific requirement that one answer govern every level.

This approach makes the contents of human linguistic preparedness an empirical question.

## Falsifiers for the post-Chomskyan program

The program requires explicit conditions under which its claims would be weakened.

### It would weaken if generic learner comparison stops discriminating theories

If radically different learner families always reproduce the same patterns whenever scaled sufficiently, computational comparison may reveal little about human priors unless developmental constraints restore discrimination.

### It would weaken if human linguistic targets cannot be specified reliably

A learnability experiment is only as meaningful as the phenomenon it attempts to reproduce. If judgments, developmental data, or cross-linguistic generalizations are unstable, the target itself needs revision.

### It would weaken if internal model explanations remain causally opaque

Behavioral similarity without mechanistic understanding limits cognitive inference. Claims about representation therefore require evidence about the underlying mechanisms.

### A lean-bias theory would be weakened by repeated child-scale failures

If diverse, high-capacity, domain-general learners repeatedly fail on human generalizations under realistic input while targeted language-specific priors consistently repair those failures, the evidence should move toward richer innate linguistic structure.

### A rich-UG theory would be weakened by repeated generic success

If diverse learners repeatedly acquire supposedly unlearnable structures from realistic input, reproduce human developmental order, reject impossible alternatives, and do so without the proposed language-specific machinery, those constraints should lose explanatory status.

These conditions specify when the theory should be revised.

## Relationship to the evidence-audit companion

The constructive framework is paired with `how-llms-challenge-chomskyan-assumptions-analytical-report`, retitled **The Learner in the Corpus**.

The companion asks what existing LLM evidence actually establishes about Chomskyan claims. The constructive program begins one step later and asks what research design follows once the evidence is treated with those limits.

The division is:

- **The Learner in the Corpus:** adjudication of existing evidence;
- **Language Under Constraint:** a positive framework for future linguistic theory and experiments.

The two remain separate because a constructive program should not be allowed to manufacture its own empirical verdict.

## Conclusion

The LLM era does not require linguistics to choose between Chomsky and the machine.

It creates opportunities for more demanding tests of linguistic explanations.

The lasting Chomskyan question concerns how a finite learner exposed to finite experience acquires a system capable of structured, open-ended language. What changes is the evidentiary standard. Proposed necessities can increasingly be tested against actual learners. Statistical success can be forced to survive child-scale data, impossible-language controls, developmental trajectories, and causal representation tests. Model failures can become evidence for stronger priors rather than embarrassing exceptions.

A post-Chomskyan theory should therefore identify and test the constraints that account for acquisition.

Its central question is:

> **What is the smallest, best-supported set of learner and environmental constraints that reproduces the human language trajectory? What experiment would show that set to be insufficient?**

The resulting theory can use computational learners to test its explanations of human acquisition.

## Sources and further reading

### Empirical foundations

- Ethan Gotlieb Wilcox, Richard Futrell, and Roger Levy, [“Using Computational Models to Test Syntactic Learnability”](https://direct.mit.edu/ling/article/55/4/805/113304/Using-Computational-Models-to-Test-Syntactic), *Linguistic Inquiry* 55, no. 4 (2024): 805–848. DOI: 10.1162/ling_a_00491.
- Nur Lan, Emmanuel Chemla, and Roni Katzir, [“Large Language Models and the Argument from the Poverty of the Stimulus”](https://doi.org/10.1162/ling_a_00533), *Linguistic Inquiry* 57, no. 2 (2026): 315–342.
- Julie Kallini, Isabel Papadimitriou, Richard Futrell, Kyle Mahowald, and Christopher Potts, [“Mission: Impossible Language Models”](https://aclanthology.org/2024.acl-long.787/), *Proceedings of ACL 2024*, 14691–14714.
- Tim Hunter, [“Kallini et al. (2024) Do Not Compare Impossible Languages with Constituency-based Ones”](https://aclanthology.org/2025.cl-2.7/), *Computational Linguistics* 51 (2025): 641–650.
- Michael Y. Hu et al., [“Findings of the Second BabyLM Challenge: Sample-Efficient Pretraining on Developmentally Plausible Corpora”](https://aclanthology.org/2024.conll-babylm.1/), in *The 2nd BabyLM Challenge at the 28th Conference on Computational Natural Language Learning*, 1–21, Association for Computational Linguistics, 2024.

- Meredith L. Rowe, [“A Longitudinal Investigation of the Role of Quantity and Quality of Child-Directed Speech in Vocabulary Development”](https://doi.org/10.1111/j.1467-8624.2012.01805.x), *Child Development* 83 (2012): 1762–1774.
- Chen Yu and Linda B. Smith, [“Embodied Attention and Word Learning by Toddlers”](https://doi.org/10.1016/j.cognition.2012.06.016), *Cognition* 125 (2012): 244–262.
- Patricia K. Kuhl, Feng-Ming Tsao, and Huei-Mei Liu, [“Foreign-Language Experience in Infancy: Effects of Short-Term Exposure and Social Interaction on Phonetic Learning”](https://doi.org/10.1073/pnas.1532872100), *PNAS* 100 (2003): 9096–9101.

### Cognitive and theoretical boundaries

- Roni Katzir, [“Why Large Language Models Are Poor Theories of Human Linguistic Cognition: A Reply to Piantadosi”](https://doi.org/10.5964/bioling.13153), *Biolinguistics* 17 (2023), e13153.
- Kyle Mahowald, Anna A. Ivanova, Idan A. Blank, Nancy Kanwisher, Joshua B. Tenenbaum, and Evelina Fedorenko, [“Dissociating Language and Thought in Large Language Models”](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416727/), *Trends in Cognitive Sciences* 28, no. 6 (2024): 517–540.
- Steven T. Piantadosi, [“Modern Language Models Refute Chomsky's Approach to Language”](https://doi.org/10.5281/zenodo.12665933), in *From Fieldwork to Linguistic Theory: A Tribute to Dan Everett*, 353–414, Language Science Press, 2024.
- Noam Chomsky, [*Aspects of the Theory of Syntax*](https://mitpress.mit.edu/9780262030113/aspects-of-the-theory-of-syntax/), MIT Press, 1965.
- Noam Chomsky, [*The Minimalist Program*](https://mitpress.mit.edu/9780262531283/the-minimalist-program/), MIT Press, 1995.

## Bounded source review — 2027-01-01

This review checks four specific descriptions of the cited studies. It does not establish that the proposed research program explains human acquisition. The Wilcox text consulted was an early corrected proof and the Lan text was a 2024 manuscript. Published bibliographic details for Lan were checked against the university record.

### Assessment records

- ART-0001-C01, filler-gap and island results. Assessment supported within the tested models and diagnostics. [Wilcox, Futrell and Levy](https://www.colinphillips.net/wp-content/uploads/2024/05/wilcox2023.pdf) report hierarchical and unbounded filler-gap generalization and attenuation in island conditions. Effects vary by model and island type. These tests do not establish human acquisition mechanisms. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0001-C02, harder wh-movement diagnostics. Assessment supported as a report of Lan and colleagues' results. [The manuscript](https://sites.socsci.uci.edu/~lpearl/colareadinggroup/readings/LanEtAl2024_LLMSPoSWhDep.pdf) reports improvement in a Wikipedia-trained Transformer after targeted enrichment for parasitic gaps and across-the-board movement. The authors treat the inference about input poverty as tentative. Other learners and realistic input regimes remain open. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0001-C03, impossible-language experiments. Assessment supported for the tested GPT-2 settings. [Kallini and colleagues](https://aclanthology.org/2024.acl-long.787.pdf) report greater difficulty for synthetic languages than for English. This finding does not establish a general human-like language bias. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0001-C04, the WORDHOP comparison. Assessment contested as evidence of constituency preference. [Hunter](https://aclanthology.org/2025.cl-2.7.pdf) identifies a difference in adjacency as well as in counting. His critique limits the typological inference and does not erase the observed model difference. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.

## Additional bounded source review — 2027-01-01

- ART-0001-C05, BabyLM data budgets. Assessment supported for the 2024 challenge. [Hu and colleagues](https://aclanthology.org/2024.conll-babylm.1/) describe two text tracks and a multimodal track. The budgets constrain training data and do not establish equivalence to a child's experience. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0001-C06, formal and functional linguistic competence. Assessment supported as an attribution to a theoretical review. [Mahowald and colleagues](https://web.mit.edu/bcs/nklab/media/pdfs/Mahowald.TICs2024.pdf) distinguish linguistic rules and regularities from language use for goals in the world. Their interpretation of model performance is task-dependent and does not settle the architecture required for human cognition. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.

## Additional assessment of debate sources — 2027-01-01

- ART-0001-C07, development of generative grammar. Assessment supported at the level of the published book descriptions. [MIT Press on Aspects](https://mitpress.mit.edu/9780262030113/aspects-of-the-theory-of-syntax/) describes a reformulation of transformational grammar. [Its description of The Minimalist Program](https://mitpress.mit.edu/9780262531283/the-minimalist-program/) identifies principles and parameters and economy as foundations. The books were not reviewed in full. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0001-C08, Piantadosi's position. Assessment supported as an attribution. [The 2024 chapter](https://doi.org/10.5281/zenodo.12665933) argues that model success challenges specific claims about the necessity of generative methods and strong innateness. Piantadosi also identifies human-sized training data as an open test. His argument does not establish that all proposed innate constraints are unnecessary. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0001-C09, Katzir's cognitive comparison. Assessment supported as an attribution. [Katzir](https://bioling.psychopen.eu/index.php/bioling/article/download/13153/13153.pdf) argues that superficially similar agreement errors can arise from different sources. His example contrasts human correction on rereading with errors attributed to model knowledge. The argument concerns the models and comparison discussed in the 2023 reply. It does not establish the behavior of every later model. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.

## Developmental input assessment — 2027-01-01

- ART-0001-C12, caregiver speech and vocabulary. Assessment supported within Rowe's longitudinal sample. [Rowe](https://doi.org/10.1111/j.1467-8624.2012.01805.x) reports that selected quality measures explained additional variation in later vocabulary after covariate adjustment. The observational association does not establish causation or generalize to all populations. The indexed abstract and methods were consulted.
- ART-0001-C13, visual context and word learning. Assessment supported within the play study. [Yu and Smith](https://doi.org/10.1016/j.cognition.2012.06.016) relate visually selective naming moments to subsequent forced-choice performance in 18-month-olds. The indexed study abstract was consulted. The finding does not establish a general account of syntax.
- ART-0001-C14, live and recorded phonetic exposure. Assessment supported within the experiments. [Kuhl and colleagues](https://doi.org/10.1073/pnas.1532872100) report Mandarin phonetic learning after live exposure in 9-month-old infants and no corresponding effect for recorded exposure. The experiments do not establish that all language learning requires live interaction.

AI-assisted review for Noetica on 2027-01-01. Independent review remains pending.
