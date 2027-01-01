# The Learner in the Corpus: What LLMs Actually Show About Chomsky

## Argument in brief

Large language models provide a means of testing specific claims about learnability. Controlled training conditions can help distinguish claims about the information available in linguistic input from claims about the capacities of the learner.

A central question in the debate over language acquisition concerns the relation between the evidence available to learners and the structured knowledge speakers acquire. Generative accounts have argued that some gaps require substantial innate constraints. Critics have questioned assumptions about the richness of the input and the power of general learning mechanisms. Evaluating these positions requires a specification of the corpus and the learning assumptions.

Neural models can be trained on controlled amounts of linguistic input under explicit architectures and objectives. Tests of generalization can then distinguish performance on new structures from memorization of training strings. Success or failure can inform an assessment of the data, the learner and the interaction between them.

The results bear differently on individual claims in the debate:

1. some specific poverty-of-the-stimulus arguments have been weakened by successful computational learners;
2. other candidate poverty-of-the-stimulus cases remain alive and may even be strengthened by model failures under realistic input constraints;
3. current models are not “bias-free” learners and therefore cannot show that language is acquired without inductive bias;
4. success at formal linguistic patterning does not establish that the same mechanism explains human cognition, meaning, reasoning, or grounded language use;
5. broad claims about what neural networks can or cannot learn increasingly need to survive direct computational tests.

The dispute increasingly concerns **which learners acquire which structures from which inputs under which constraints**.

## Five claims that should not be collapsed into one

Arguments about Chomsky and LLMs become confused when several distinct questions are treated as interchangeable.

### 1. Can a statistical learner acquire a particular linguistic generalization?

This is a learnability question. It can often be tested directly by training models on specified corpora and evaluating their behavior on held-out constructions.

### 2. Can a learner do so from developmentally plausible input?

A structure may be learnable from hundreds of billions of tokens yet not learnable from anything resembling the linguistic experience of a child. Data quantity, distribution, modality, and developmental order therefore matter.

### 3. Does successful learning eliminate the need for innate bias?

No. Every learner has inductive biases. A Transformer has an architecture, tokenization scheme, context structure, optimization procedure, objective function, parameterization, and training regime. The relevant scientific question is not **bias or no bias**, but **which biases are necessary for which generalizations** and whether those biases must be specifically linguistic.

### 4. Is the learner a good model of human linguistic cognition?

Behavioral success on a construction does not establish identity of mechanism. A model may demonstrate that information is extractable from a corpus without reproducing the representations, data efficiency, developmental trajectory, memory limits, error profile, or neural organization of human learners.

### 5. Does linguistic success amount to understanding or thought?

This is a different question again. Work in cognitive science increasingly distinguishes **formal linguistic competence**—mastery of linguistic form and structural regularities—from the broader capacities required to use language in reasoning, social interaction, world modeling, and action. An LLM can be scientifically informative about the first without thereby becoming a complete model of the second.

An assessment of the debate requires separate answers to these questions.

## What the poverty-of-the-stimulus argument actually asks

The argument from the poverty of the stimulus is strongest when a human learner reliably acquires some linguistic generalization that does not appear to be warranted by the learner's experience unless the learner arrives with relevant prior structure.

Establishing that the learner's experience does not warrant the generalization is difficult. Human corpora are large and structured; indirect statistical cues can be subtle; proposed general-purpose learning procedures can extract regularities that are not obvious to introspection. Merely observing that children are rarely explicitly taught a rule does not establish that their input contains insufficient evidence for acquiring it.

This is where computational models become valuable even when they are not accepted as cognitive replicas. A learner can be trained on a controlled corpus and asked whether it develops the relevant generalization. A successful learner is a constructive counterexample to at least one claim of impossibility: it shows that **some specified learning system can extract enough information from the specified data**. A failed learner is weaker evidence because failure may reflect limitations of the architecture or optimization rather than poverty of the stimulus. But if many capable learners fail, and performance improves when the relevant evidence is artificially enriched, the failure becomes increasingly interesting.

The experiment therefore specifies three components.

| Component | Question |
| --- | --- |
| **Input** | What evidence is actually available, in what quantity and distribution? |
| **Learner** | What architecture, objective, memory, and inductive biases process that evidence? |
| **Target** | What human generalization must be reproduced, including successes and characteristic errors? |

An argument about innateness requires adequate specification of all three.

## A real success: filler-gap dependencies and islands

One example of how neural models inform a traditional learnability argument is Ethan Gotlieb Wilcox, Richard Futrell, and Roger Levy's study, [“Using Computational Models to Test Syntactic Learnability”](https://direct.mit.edu/ling/article/55/4/805/113304/Using-Computational-Models-to-Test-Syntactic), published in *Linguistic Inquiry*.

English wh-dependencies involve relationships between a displaced element and a gap, as in questions where a fronted phrase is interpreted at a later position. Human speakers are also sensitive to **island constraints**: some syntactic environments sharply restrict where such dependencies may occur. These phenomena have often figured in poverty-of-the-stimulus reasoning because the relevant constraints are abstract, hierarchical, and not taught explicitly.

Wilcox and colleagues trained autoregressive neural language models and tested them with factorial psycholinguistic diagnostics rather than asking whether they merely produced plausible sentences. The models acquired the basic filler-gap contingency, showed evidence of unbounded and hierarchical generalization, and attenuated their expectation for a gap inside island environments. The authors therefore concluded that their results provide evidence **against a poverty-of-the-stimulus argument for this particular structure**.

The scope of the result is important. The result does not establish that Universal Grammar is false, that children learn syntax exactly like the tested networks, or that every island phenomenon follows from distributional learning. It weakens the claim that the relevant filler-gap and island behavior is unavailable to a sufficiently capable learner from exposure.

The computational challenge specifies a phenomenon, a corpus, a learner, a diagnostic, and a result.

## The counter-result: harder wh-movement phenomena

The same methodology can also produce evidence in the opposite direction.

Nur Lan, Emmanuel Chemla, and Roni Katzir extended the wh-movement test in [“Large Language Models and the Argument from the Poverty of the Stimulus”](https://doi.org/10.1162/ling_a_00533), published in *Linguistic Inquiry* in 2026. They focus especially on **parasitic gaps** and **across-the-board movement**, constructions in which an additional gap can alter the acceptability pattern that a simple island account would predict.

They report that the tested networks did not adequately approximate the human pattern on these diagnostics. The training corpora varied substantially in size, from CHILDES speech to much larger text collections. More importantly, one model improved substantially when its training corpus was artificially enriched with examples of the rare constructions. Lan and colleagues interpret this result cautiously but argue that it is consistent with the stimulus being too poor, rather than the learner merely lacking enough capacity.

Comparison with Wilcox et al. clarifies the scope of both results.

- a family of neural learners can acquire some nontrivial wh-dependency generalizations from ordinary distributional input;
- success on those easier diagnostics does not automatically extend to the entire system;
- model failure on the harder phenomena becomes informative when enriched evidence improves learning;
- neither paper settles how much innate structure humans possess.

These findings allow a more specific assessment of poverty-of-the-stimulus arguments. Researchers can ask which parts of a syntactic system are recoverable by particular learners under specified data regimes.

## Data scale is not a technical footnote

A common overreach treats an LLM trained on web-scale text as if it were a direct counterexample to child language acquisition. That inference requires additional evidence.

Large production models are ordinarily trained on vastly more text than a child hears or reads during language development. A model that succeeds only after consuming an enormous corpus may demonstrate that a pattern is present in the statistical structure of language while saying little about whether a human learner could infer it from developmentally realistic exposure.

The [2024 BabyLM Challenge](https://aclanthology.org/2024.conll-babylm.1/) addresses this issue with 10-million-word and 100-million-word text tracks and a 100-million-word multimodal track. The challenge deliberately constrains pretraining data—most prominently to 10-million- and 100-million-word tracks—to study sample-efficient language learning rather than treating scale as free. Its existence reflects a genuine methodological problem: computational systems and children often occupy radically different input regimes.

Developmental studies identify additional dimensions of input. Rowe found associations between features of caregiver speech and later vocabulary in 50 parent-child dyads. Yu and Smith linked word learning during play to visually selective naming moments. Kuhl and colleagues observed phonetic learning in a live Mandarin exposure condition but no corresponding effect in their recorded conditions. These studies concern vocabulary or phonetic learning and do not directly test the acquisition of syntactic constraints. [Rowe](https://doi.org/10.1111/j.1467-8624.2012.01805.x), [Yu and Smith](https://doi.org/10.1016/j.cognition.2012.06.016), [Kuhl and colleagues](https://doi.org/10.1073/pnas.1532872100).

Developmentally constrained modeling does not make a neural network into a child. The child receives speech, gesture, shared attention, perception, social feedback, action, and a temporally ordered developmental environment rather than a shuffled text corpus. But matching the data budget more closely removes one of the most obvious confounds. A claim that a generic learner can explain human acquisition becomes much stronger if it survives **child-scale data, child-like ordering, and child-relevant evaluation**.

Conversely, a model that fails under such conditions should not immediately be declared proof of innate grammar. The architecture may simply be poor. Competitive modeling can test this possibility by changing the learner while holding the input and target behavior fixed.

## No neural learner is “without priors”

Another common overclaim is that LLMs learn language through “statistics alone” with no innate structure. That phrasing confuses the absence of hand-coded linguistic rules with the absence of inductive bias.

Transformers impose strong assumptions about computation. They process token sequences through particular attention and feed-forward operations; they use positional information, finite context, specific training objectives, and optimization procedures; and their tokenization determines which regularities are visible at the input level. Even apparently generic architectural choices can favor some patterns over others.

One uninformative comparison is

> Universal Grammar **versus** a learner with no prior structure.

Every proposed learner already has some prior structure.

The informative question is

> **Which prior structures are needed to produce human-like generalization from realistic input?**

Those priors might be language-specific, domain-general, architectural, memory-based, attentional, social, perceptual, or combinations of these. LLMs make the hypothesis space larger because they demonstrate the surprising power of relatively general predictive learners. They do not make priors disappear.

Roni Katzir's [reply to Piantadosi](https://doi.org/10.5964/bioling.13153) is valuable precisely because it presses on this distinction between a successful engineering system and a theory of human linguistic cognition. Katzir's distinction sets a requirement for a cognitive theory. It must explain why humans learn particular patterns with the representations, limitations, and data available to them.

## “Impossible languages” become experimentally testable

A second important dispute concerns the **possible-language problem**. Generative theories have often sought constraints that characterize languages humans could naturally acquire while excluding formally imaginable but humanly impossible systems.

Noam Chomsky and coauthors have argued that data-driven language models are not constrained in the right way and can in effect learn systems that a human child would not. That claim is empirically testable.

Julie Kallini and colleagues did exactly that in [“Mission: Impossible Language Models”](https://aclanthology.org/2024.acl-long.787/). They constructed synthetic transformations of English designed to span a range from relatively natural-looking alterations to strongly unnatural rules, including transformations based on word position. They trained GPT-2-small models on the resulting languages and found that the models generally had greater difficulty learning the impossible languages than ordinary English. Their result challenges the categorical claim that the model class is indifferent between possible and impossible languages.

The result does not establish that the models have acquired Universal Grammar. Tim Hunter's 2025 response, [“Kallini et al. (2024) Do Not Compare Impossible Languages with Constituency-based Ones”](https://aclanthology.org/2025.cl-2.7/), argues that WORDHOP and NOHOP differ in both counting and dependency distance. NOHOP places the marker adjacent to the verb, whereas WORDHOP separates them by four words. The comparison therefore cannot isolate a preference for constituency over counting.

The dispute identifies requirements for further experimental design.

1. define an independently motivated space of possible and impossible languages;
2. control complexity and surface statistics;
3. train multiple learner classes;
4. compare learning curves and generalization;
5. ask whether the ranking matches human acquisition and typology.

The advance is that **possible-language bias can now be measured**.

## Competence and performance are not erased by prediction

LLM success does not refute the distinction between linguistic competence and performance.

Chomsky's distinction was intended to separate a speaker's linguistic knowledge from the contingent limitations and disturbances involved in actual language use. Whether that exact formulation is the best theory is contestable, but the general scientific need to distinguish **knowledge from the process that expresses knowledge under finite resources** remains.

A model's next-token behavior is also produced by a particular computational process under particular constraints. Its errors need not have the same source as human errors. Katzir illustrates this distinction with agreement errors. His argument contrasts a human speaker's ability to correct an error on rereading with errors attributed to a model's learned knowledge.

Computational modeling can therefore refine this distinction rather than eliminate it. A useful model should ask separately:

- what representations support the generalization;
- what computations retrieve and use them;
- what errors arise from the learned representation;
- what errors arise from memory, context, decoding, or task demands.

Neural models make the distinction more experimentally concrete because researchers can manipulate internal representation and online behavior separately.

## Language is not identical to thought

A system's linguistic fluency alone provides limited evidence about its capacity for broader human cognition.

Kyle Mahowald, Anna Ivanova, Idan Blank, Nancy Kanwisher, Joshua Tenenbaum, and Evelina Fedorenko argue in [“Dissociating language and thought in large language models”](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416727/) for a distinction between **formal linguistic competence** and **functional linguistic competence**. Contemporary LLMs are often remarkably strong at the former: they capture many structural, lexical, and combinatorial regularities of language. Their ability to connect language reliably to world knowledge, reasoning, situation models, and social goals is more uneven and can depend on additional training or systems.

That distinction prevents two symmetrical mistakes.

The first is the pro-LLM mistake:

> fluent language therefore proves human-like thought.

The second is the anti-LLM mistake:

> failures of reasoning or grounding therefore prove that the model has learned nothing scientifically interesting about language.

Both inferences are too broad. A language model can be an informative experimental model of some formal linguistic phenomena while leaving broader cognition unexplained.

## What has actually been weakened

The strongest challenges concern specific claims about Universal Grammar and linguistic learnability.

### 1. Armchair claims of unlearnability are less defensible

A learner that acquires a generalization from distributional evidence challenges claims that such learning is implausible. The force of the counterexample depends on the model's data, architecture, and evaluation.

### 2. Some specific poverty-of-the-stimulus arguments have lost force

Wilcox et al.'s filler-gap/island results are a concrete example. The appropriate conclusion is local: one formerly difficult-looking domain contains more learnable structure than a strong poverty-of-the-stimulus reading predicted.

### 3. Generic statistical learners are more structurally powerful than many linguists expected

Modern predictive models learn hierarchical and long-distance regularities that earlier caricatures of “mere statistics” would not have predicted. That matters even when the models remain cognitively implausible in other respects.

### 4. Categorical claims about impossible-language indifference require evidence

Kallini et al. show why this is now an experimental question. Hunter's critique then shows how demanding the experiment must be.

### 5. Linguistic theory can use model failure as evidence

Lan, Chemla, and Katzir demonstrate the reverse direction: computational learners can be used to strengthen an argument for insufficient input when failure persists under controlled conditions and improves after targeted enrichment.

A method that can produce evidence for either position permits a more informative comparison of the competing accounts.

## What LLMs have not established

Several stronger claims do not survive review.

| Claim | Status after review |
| --- | --- |
| LLMs show grammar can be learned with **no inductive bias** | **Rejected.** Every model embodies biases; the question is which kinds are required. |
| Web-scale LLM training directly models child acquisition | **Rejected.** Data scale, modality, developmental order, and social environment differ dramatically. |
| Successful neural syntax refutes Universal Grammar in general | **Not established.** Results bear on particular proposed constraints and learning arguments. |
| Current LLMs are equally able to learn humanly possible and impossible languages | **Empirically challenged, not settled.** Kallini et al. report asymmetries; Hunter identifies an important confound. |
| Competence/performance is obsolete because prediction works | **Rejected.** Representation and use remain distinct explanatory problems. |
| Linguistic fluency demonstrates human-like thought or grounding | **Rejected.** Formal language competence and broader functional cognition must be evaluated separately. |
| LLM failures vindicate strong language-specific innateness | **Not established.** Failure can arise from the learner, input, optimization, or evaluation. |
| LLMs are irrelevant to linguistic theory unless they are humanlike in every respect | **Rejected as a methodological requirement.** Models can test learnability and information in the input without being complete cognitive replicas. |

## A better standard: adversarial learnability experiments

The most promising synthesis is to treat computational learners as **adversarial tests of linguistic necessity claims**.

Suppose a theory claims that humans must possess prior structure **B** to acquire phenomenon **P** from input **D**. A serious test should not simply train the largest available model and celebrate a benchmark score. It should construct a family of learners with different biases and ask what is minimally required to reproduce the human pattern.

A strong experiment therefore specifies:

1. **Target phenomenon.** What exact human generalization is at issue?
2. **Input regime.** How much data, of what kind, in what distribution and developmental order?
3. **Learner family.** What architecture and inductive biases are present?
4. **Training objective.** What information is the learner rewarded for extracting?
5. **Human benchmark.** What judgments, production patterns, acquisition timing, and error profiles must be matched?
6. **Counterfactuals.** Does the learner also acquire patterns humans systematically reject?
7. **Ablations.** Which biases or data sources are necessary for success?
8. **Replication across learners.** Is the result peculiar to one architecture or robust across plausible alternatives?

Under this standard, success and failure are both useful. A generic learner that repeatedly acquires a structure from realistic data weakens the case for rich domain-specific prior knowledge. A wide family of generic learners that repeatedly fails while humans converge rapidly—and succeeds only when supplied with a particular structural bias—strengthens the case for that bias.

The argument becomes cumulative rather than theatrical.

## Relationship to the constructive companion essay

The empirical audit and `a-post-chomskyan-theory-of-language-in-the-age-of-llms` are deliberately separated by function.

The division of labor is important:

- **The Learner in the Corpus:** What has LLM evidence actually weakened, preserved, or left unresolved in Chomskyan arguments?
- **Language Under Constraint:** What should a language theory look like once computational learnability becomes a first-class source of evidence?

Keeping the two artifacts separate prevents a constructive program from predetermining the empirical verdict.

## Conclusion

Large language models have made the innateness debate more amenable to experimental investigation.

They show that powerful predictive learners can acquire linguistic structure that was once easy to dismiss as beyond “statistics.” They have weakened particular poverty-of-the-stimulus arguments and forced claims about impossible languages to become experimental. At the same time, developmentally constrained failures, data-efficiency gaps, architectural differences, and the distinction between formal language and broader cognition block the stronger conclusion that human language acquisition has been explained by scale alone.

The durable lesson is methodological:

> **What can a specified learner acquire from a specified input, which biases make the difference, and how closely does the resulting generalization match human behavior?**

This question permits direct comparison of competing explanations.

## Sources and further reading

### Core learnability studies

- Ethan Gotlieb Wilcox, Richard Futrell, and Roger Levy, [“Using Computational Models to Test Syntactic Learnability”](https://direct.mit.edu/ling/article/55/4/805/113304/Using-Computational-Models-to-Test-Syntactic), *Linguistic Inquiry* 55, no. 4 (2024): 805–848. DOI: 10.1162/ling_a_00491.
- Nur Lan, Emmanuel Chemla, and Roni Katzir, [“Large Language Models and the Argument from the Poverty of the Stimulus”](https://doi.org/10.1162/ling_a_00533), *Linguistic Inquiry* 57, no. 2 (2026): 315–342.
- Julie Kallini, Isabel Papadimitriou, Richard Futrell, Kyle Mahowald, and Christopher Potts, [“Mission: Impossible Language Models”](https://aclanthology.org/2024.acl-long.787/), *Proceedings of ACL 2024*, 14691–14714. DOI: 10.18653/v1/2024.acl-long.787.
- Tim Hunter, [“Kallini et al. (2024) Do Not Compare Impossible Languages with Constituency-based Ones”](https://aclanthology.org/2025.cl-2.7/), *Computational Linguistics* 51 (2025): 641–650. DOI: 10.1162/coli_a_00554.

### Data efficiency and cognitive comparison

- Michael Y. Hu et al., [“Findings of the Second BabyLM Challenge: Sample-Efficient Pretraining on Developmentally Plausible Corpora”](https://aclanthology.org/2024.conll-babylm.1/), in *The 2nd BabyLM Challenge at the 28th Conference on Computational Natural Language Learning*, 1–21, Association for Computational Linguistics, 2024.
- Roni Katzir, [“Why Large Language Models Are Poor Theories of Human Linguistic Cognition: A Reply to Piantadosi”](https://doi.org/10.5964/bioling.13153), *Biolinguistics* 17 (2023), e13153.
- Kyle Mahowald, Anna A. Ivanova, Idan A. Blank, Nancy Kanwisher, Joshua B. Tenenbaum, and Evelina Fedorenko, [“Dissociating Language and Thought in Large Language Models”](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416727/), *Trends in Cognitive Sciences* 28, no. 6 (2024): 517–540. DOI: 10.1016/j.tics.2024.01.011.

- Meredith L. Rowe, [“A Longitudinal Investigation of the Role of Quantity and Quality of Child-Directed Speech in Vocabulary Development”](https://doi.org/10.1111/j.1467-8624.2012.01805.x), *Child Development* 83 (2012): 1762–1774.
- Chen Yu and Linda B. Smith, [“Embodied Attention and Word Learning by Toddlers”](https://doi.org/10.1016/j.cognition.2012.06.016), *Cognition* 125 (2012): 244–262.
- Patricia K. Kuhl, Feng-Ming Tsao, and Huei-Mei Liu, [“Foreign-Language Experience in Infancy: Effects of Short-Term Exposure and Social Interaction on Phonetic Learning”](https://doi.org/10.1073/pnas.1532872100), *PNAS* 100 (2003): 9096–9101.

### Positions in the debate

- Steven T. Piantadosi, [“Modern Language Models Refute Chomsky's Approach to Language”](https://doi.org/10.5281/zenodo.12665933), in *From Fieldwork to Linguistic Theory: A Tribute to Dan Everett*, 353–414, Language Science Press, 2024.
- Noam Chomsky, Ian Roberts, and Jeffrey Watumull, [“The False Promise of ChatGPT”](https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html), *The New York Times*, March 8, 2023.
- Ramin Mirfakhraie, [“ChatGPT and Human Intelligence: Noam Chomsky Responds to Critics”](https://chomsky.info/20230424-2/), interview with Noam Chomsky, *Monthly Review Online*, April 24, 2023.
- Noam Chomsky, [*Aspects of the Theory of Syntax*](https://mitpress.mit.edu/9780262030113/aspects-of-the-theory-of-syntax/), MIT Press, 1965, and [*The Minimalist Program*](https://mitpress.mit.edu/9780262531283/the-minimalist-program/), MIT Press, 1995, for the historical development of the generative research program.

## Bounded source review — 2027-01-01

This review checks four descriptions of the cited studies. It does not determine whether the models reproduce human acquisition. The Wilcox text consulted was an early corrected proof and the Lan text was a 2024 manuscript. Published bibliographic details for Lan were checked against the university record.

### Assessment records

- ART-0002-C01, filler-gap and island results. Assessment supported within the tested models and diagnostics. [Wilcox, Futrell and Levy](https://www.colinphillips.net/wp-content/uploads/2024/05/wilcox2023.pdf) report hierarchical and unbounded filler-gap generalization and attenuation in island conditions. Effects vary by model and island type. These tests do not establish human acquisition mechanisms. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C02, harder wh-movement diagnostics. Assessment supported as a report of Lan and colleagues' results. [The manuscript](https://sites.socsci.uci.edu/~lpearl/colareadinggroup/readings/LanEtAl2024_LLMSPoSWhDep.pdf) reports improvement in a Wikipedia-trained Transformer after targeted enrichment for parasitic gaps and across-the-board movement. The authors treat the inference about input poverty as tentative. Other learners and realistic input regimes remain open. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C03, impossible-language experiments. Assessment supported for the tested GPT-2 settings. [Kallini and colleagues](https://aclanthology.org/2024.acl-long.787.pdf) report greater difficulty for synthetic languages than for English. This finding does not establish a general human-like language bias. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C04, the WORDHOP comparison. Assessment contested as evidence of constituency preference. [Hunter](https://aclanthology.org/2025.cl-2.7.pdf) identifies a difference in adjacency as well as in counting. His critique limits the typological inference and does not erase the observed model difference. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.

## Additional bounded source review — 2027-01-01

- ART-0002-C05, BabyLM data budgets. Assessment supported for the 2024 challenge. [Hu and colleagues](https://aclanthology.org/2024.conll-babylm.1/) describe two text tracks and a multimodal track. The budgets constrain training data and do not establish equivalence to a child's experience. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C06, formal and functional linguistic competence. Assessment supported as an attribution to a theoretical review. [Mahowald and colleagues](https://web.mit.edu/bcs/nklab/media/pdfs/Mahowald.TICs2024.pdf) distinguish linguistic rules and regularities from language use for goals in the world. Their interpretation of model performance is task-dependent and does not settle the architecture required for human cognition. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.

## Additional assessment of debate sources — 2027-01-01

- ART-0002-C07, development of generative grammar. Assessment supported at the level of the published book descriptions. [MIT Press on Aspects](https://mitpress.mit.edu/9780262030113/aspects-of-the-theory-of-syntax/) describes a reformulation of transformational grammar. [Its description of The Minimalist Program](https://mitpress.mit.edu/9780262531283/the-minimalist-program/) identifies principles and parameters and economy as foundations. The books were not reviewed in full. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C08, Piantadosi's position. Assessment supported as an attribution. [The 2024 chapter](https://doi.org/10.5281/zenodo.12665933) argues that model success challenges specific claims about the necessity of generative methods and strong innateness. Piantadosi also identifies human-sized training data as an open test. His argument does not establish that all proposed innate constraints are unnecessary. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C09, Katzir's cognitive comparison. Assessment supported as an attribution. [Katzir](https://bioling.psychopen.eu/index.php/bioling/article/download/13153/13153.pdf) argues that superficially similar agreement errors can arise from different sources. His example contrasts human correction on rereading with errors attributed to model knowledge. The argument concerns the models and comparison discussed in the 2023 reply. It does not establish the behavior of every later model. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C10, the Chomsky, Roberts and Watumull position. Assessment supported as an attribution. [The 2023 essay](https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html) claims comparable facility with possible and impossible languages. The text was checked using a [copy of the published essay](https://media.muckrack.com/portfolio/items/2548498/Noam.Chomsky.Chat.pdf) because the publisher page was inaccessible. The claim itself remains subject to the experimental limitations discussed above. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.
- ART-0002-C11, interview provenance. Assessment supported for bibliographic attribution. The [reprinted interview](https://chomsky.info/20230424-2/) identifies Ramin Mirfakhraie as interviewer, Noam Chomsky as interviewee and April 24, 2023 as the publication date. It provides a position in the debate and does not independently validate the empirical claims. Reviewed with AI assistance for Noetica on 2027-01-01. Independent review remains pending.

## Developmental input assessment — 2027-01-01

- ART-0002-C12, caregiver speech and vocabulary. Assessment supported within Rowe's longitudinal sample. [Rowe](https://doi.org/10.1111/j.1467-8624.2012.01805.x) reports that selected quality measures explained additional variation in later vocabulary after covariate adjustment. The observational association does not establish causation or generalize to all populations. The indexed abstract and methods were consulted.
- ART-0002-C13, visual context and word learning. Assessment supported within the play study. [Yu and Smith](https://doi.org/10.1016/j.cognition.2012.06.016) relate visually selective naming moments to subsequent forced-choice performance in 18-month-olds. The indexed study abstract was consulted. The finding does not establish a general account of syntax.
- ART-0002-C14, live and recorded phonetic exposure. Assessment supported within the experiments. [Kuhl and colleagues](https://doi.org/10.1073/pnas.1532872100) report Mandarin phonetic learning after live exposure in 9-month-old infants and no corresponding effect for recorded exposure. The experiments do not establish that all language learning requires live interaction.

AI-assisted review for Noetica on 2027-01-01. Independent review remains pending.
