# Behavioral Impulses and Strategic Persistence

## The inherited question

The 2023 essay, later catalogued as “Aggression as Iteration Rate,” asks whether behavior can be modeled as the interaction of multiple motivational impulses whose relative strength changes with an organism's conditions. It then describes aggression as the persistence of a strategy toward a goal, especially under scarcity and competition.

Two ideas are worth separating and preserving:

1. A changing set of motivational pressures may help explain how an organism selects among possible actions.
2. Persistence in pursuing a strategy may vary with context, expected consequences and available alternatives.

The inherited text does not yet define a measurable impulse, an update equation, an iteration rate or an empirically testable decision rule. It is a conceptual sketch, not a mathematical theory of behavior. The present edition makes that limitation explicit and separates strategic persistence from aggression as studied in psychology.

## Four different concepts

The original essay uses “aggression” for a broad class of goal-directed activity, including chess. This is an evocative metaphor, but it conflates distinct constructs.

- **Goal pursuit** is the attempt to bring about a desired state.
- **Strategic persistence** is the continuation of a chosen plan despite costs, obstacles or delay.
- **Competition** occurs when agents' objectives or access to resources conflict.
- **Aggression**, in a standard psychological usage, is behavior directed toward another individual with the proximate intent to cause harm, where the actor believes the target is motivated to avoid that harm.

Chess can involve intense competition and strategic persistence without being aggression in this sense. A mugging can be both goal-directed and aggressive because it involves intended harm to another person. The distinction matters: a theory of strategic persistence should not silently redefine aggression and then claim to explain the psychological phenomenon.

Anderson and Bushman's review of human aggression describes a field involving situational and personal factors mediated through cognition, affect and arousal, rather than a single general tendency to pursue any goal. [Anderson and Bushman, 2002](https://doi.org/10.1146/annurev.psych.53.100901.135231).

## A bounded model of competing motivational pressures

The inherited essay imagines an organism as subject to multiple motivational impulses—such as hunger, sleep, safety, social interaction and exploration—whose relative salience changes with conditions. This can be represented abstractly without assuming that the proposed variables are already measurable.

Let:

```text
u_i(t) >= 0
```

denote a latent activation score for motivational factor i at time t. If at least one score is positive, a normalized representation can be defined:

```text
w_i(t) = u_i(t) / sum_j u_j(t)
sum_i w_i(t) = 1
```

This construction has a precise but limited interpretation: it represents relative weights within the chosen set of factors. It does not automatically give the probability that a behavior will occur, nor does it measure the absolute strength of an organism's drives.

Normalization also imposes a compositional constraint. If one relative weight rises, at least one other relative weight must fall, even if several underlying drives have increased in absolute terms. The inherited essay's claim that the growth of one impulse must occur at the expense of all others is therefore a modeling assumption, not an established biological law.

A further model would need to specify how these latent weights relate to available actions. One possible notation is:

```text
P(action at time t | weights, context, history)
```

But the mapping is not supplied by the original essay. A winner-takes-all threshold, a probabilistic choice rule, a hierarchy of needs and simultaneous action selection are different models. They should not be treated as interchangeable.

## Conditions, scarcity and competition

The source proposes that time of day, homeostatic demands, scarcity and competition change the relative strength of impulses. These are reasonable candidate variables for investigation, but the direction and size of their effects cannot be assumed in advance.

Scarcity is not the same as competition. Scarcity describes limited resources relative to demand; competition concerns interactions among agents seeking access to resources. Urgency, perceived threat, available substitutes, social relationships and institutional rules may further alter the response.

Scarcity may lead to rivalry in some circumstances, but it can also encourage sharing, coordination, withdrawal or a change of goal. A useful model would therefore estimate context-dependent effects rather than build in a universal scarcity multiplier.

The original famine-and-food example is best understood as an illustrative scenario. It does not establish that a hungry organism will always disregard safety, mating, social interaction or other needs. Such predictions require species-specific evidence and explicit conditions.

## Strategic persistence is not an iteration rate

The source describes aggression as the “stickiness” of a strategy. Renamed as strategic persistence, this could be a distinct variable: the likelihood that an agent continues a strategy rather than revising, abandoning or replacing it.

A formal model might distinguish:

- the current motivational state;
- the strategy selected;
- the costs and expected benefits of continuing;
- the conditions under which the agent switches strategies.

No iteration-rate equation is provided in the inherited manuscript. A rate would require a defined event or transition, a unit of time or number of opportunities, and a measurement procedure. Until those are supplied, “iteration rate” remains a title-level metaphor rather than a mathematical quantity.

The persistence of a strategy should also not be assumed to be aggression. An agent can persist in learning an instrument, searching for food, solving a puzzle or negotiating without intending harm. Conversely, an aggressive act may be brief rather than persistent.

## Genetics, environment and phenotype

The inherited essay makes a much stronger claim: all behavior is genetic in origin, the phenotype is a subset of the genome, and an individual's tolerance for aggression is likely inherited from their parents. These claims are not supported by the source and require substantial correction.

A phenotype is an organism's observable traits, influenced by both genomic makeup and environmental factors. It is not a subset of the genome. The National Human Genome Research Institute explicitly describes phenotype as arising from both genotype and environmental influences, including the possibility that environmental effects may be substantial. [NHGRI, “Phenotype”](https://www.genome.gov/genetics-glossary/Phenotype).

Heritability is also frequently misunderstood. It describes how much of the variation in a trait within a particular population and environment is associated with genetic variation. It does not state what percentage of an individual's trait is caused by genes, identify the relevant genes, or establish that a trait cannot change. Estimates can vary across populations and environments. [MedlinePlus Genetics, “What is heritability?”](https://medlineplus.gov/genetics/understanding/inheritance/heritability/).

Research does find genetic contributions to variation in broadly defined aggression, but this does not validate the essay's proposed inherited “aggression tolerance” variable. Odintsova and colleagues' review found that the molecular genetic basis of aggression remained mostly unknown and that associations were not consistently replicated across the genome-wide studies they reviewed. [Odintsova et al., 2019](https://doi.org/10.1097/YPG.0000000000000239). A later systematic review of childhood aggression likewise found inconsistent methods and inconclusive findings for genetic main effects and gene-environment interactions, calling for larger, more diverse samples and standardized phenotype definitions. [Koyama et al., 2024](https://doi.org/10.1038/s41398-024-02870-7).

The correct conclusion is neither that genes are irrelevant nor that aggression is genetically predetermined. The inherited text does not define or measure a distinct aggression-tolerance trait, and family resemblance alone would not establish genetic inheritance.

## Personality and the rejection of a single causal story

The source argues that individuals differ in their tolerance for aggressive action and that this tolerance determines which strategies they will consider. A more cautious version would ask whether stable individual differences predict willingness to persist, tolerate risk, compete, confront or intentionally harm others.

These are not the same outcome. Personality, learned behavior, developmental history, social norms, situational incentives and access to alternatives may all matter. A future study would need to define its target construct and distinguish it from adjacent traits.

The original essay's rejection of free will is not required for this model. A deterministic, stochastic or mixed account of behavior would each need to specify how observations relate to proposed motivational variables. The metaphysical question should not substitute for an operational model.

## Preliminary claim assessment

| Inherited proposition | Editorial status |
| --- | --- |
| Behavior reflects multiple competing motivational pressures. | Useful conceptual hypothesis; variables and measurement remain unspecified. |
| Relative impulse strengths can be normalized to sum to one. | Mathematically valid representation; not evidence that drives are zero-sum or probabilistic. |
| Scarcity and competition universally increase aggression. | Not established; effects may depend on context and available strategies. |
| Aggression is the persistence of any goal-directed strategy. | Rejected as a psychological definition; relabelled strategic persistence. |
| Aggression tolerance is inherited as a simple individual trait. | Not established; requires a distinct construct and evidence. |
| Phenotype is a subset of the genome. | Incorrect; phenotype reflects genomic and environmental influences. |
| All behavior is genetic in origin. | Overstated; no such universal causal conclusion follows from the inherited essay. |

## A research program that remains unactivated

The strongest recoverable idea is a model of motivational competition and strategic persistence, not a general theory of aggression. A future investigation would need to:

1. define a finite or otherwise tractable set of motivational constructs;
2. specify whether each variable measures absolute activation, relative salience or probability of action;
3. distinguish concurrent motives from mutually exclusive choices;
4. define strategy continuation and switching as observable events;
5. separate competition, assertiveness, coercion and aggression;
6. identify context-specific predictions and plausible counterexamples;
7. evaluate the model against behavioral data with transparent measurement and uncertainty.

The related proposal RQ-0094, “Charisma, assertiveness and resource-dependent social influence,” remains a candidate and has not been activated. It should be used to prevent conceptual duplication, not treated as evidence for this model.

## Conclusion

The inherited essay's most promising intuition is that behavior may be understood through changing motivational pressures and the persistence or revision of strategies. Its use of “aggression” is too broad, its genetic account is too deterministic, and its mathematical machinery is not yet specified.

A more defensible project begins with competing motivational variables and strategic persistence as separate constructs. Aggression can then be studied as one possible class of behavior under a distinct operational definition. This preserves the original ambition while making clear what must be defined, measured and tested before a mathematical theory can be claimed.

## References

- Anderson, Craig A., and Brad J. Bushman. “Human Aggression.” *Annual Review of Psychology* 53 (2002): 27–51. [https://doi.org/10.1146/annurev.psych.53.100901.135231](https://doi.org/10.1146/annurev.psych.53.100901.135231).
- Odintsova, Veronika V., et al. “Genomics of Human Aggression: Current State of Genome-Wide Studies and an Automated Systematic Review Tool.” *Psychiatric Genetics* 29, no. 5 (2019): 170–190. [https://doi.org/10.1097/YPG.0000000000000239](https://doi.org/10.1097/YPG.0000000000000239).
- Koyama, Emiko, Tuana Kant, Atsushi Takata, James L. Kennedy, and Clement C. Zai. “Genetics of Child Aggression, a Systematic Review.” *Translational Psychiatry* 14 (2024): 252. [https://doi.org/10.1038/s41398-024-02870-7](https://doi.org/10.1038/s41398-024-02870-7).
- National Human Genome Research Institute. [“Phenotype.”](https://www.genome.gov/genetics-glossary/Phenotype).
- MedlinePlus Genetics. [“What Is Heritability?”](https://medlineplus.gov/genetics/understanding/inheritance/heritability/).

## Editorial provenance

This is an AI-assisted reconstruction of the inherited essay, whose Markdown metadata title was “Aggression as Iteration Rate.” The original Markdown, metadata and LaTeX source are preserved separately. The LaTeX title page uses “Aggression as Behavioral Iteration” and dates the manuscript June 29, 2023; the Markdown metadata dates the package February 11, 2026. The version chronology is unresolved.

The present title reflects the narrower constructs retained in the revision. The original epigraphs and polemical passages remain in the immutable source and are not reproduced here. No empirical data were analyzed, no behavioral model was fitted, and no independent peer review has been performed.

## Bounded formal review — 2027-01-01

AI-assisted check of the illustrative normalization. For finitely many nonnegative u_i with positive sum S, the weights w_i = u_i / S sum to one. If one weight increases between two states and the index set is fixed, at least one other weight must decrease. Absolute scores can still rise together. For example, scores (1, 1) becoming (3, 2) gives weights (1/2, 1/2) becoming (3/5, 2/5).

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0048-C01 | derived | Dividing each score by their positive sum makes the weights sum to one. | Normalized model | The factor set is finite and S is positive. | The all-zero case has no defined normalization. | The scores have no validated measurement scale. |
| ART-0048-C02 | derived | In the numerical example both scores increase while the second relative weight falls. | Relative versus absolute change | The same factors are compared across states. | The calculation does not determine action probabilities. | No behavioral or biological data were fitted. |
