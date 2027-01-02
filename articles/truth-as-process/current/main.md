# Truth as Process

## The question: truth, time and computation

The inherited essay begins from a dissatisfaction with treating every question as though its answer must be delivered as a single, instantaneous verdict. It uses the halting problem to motivate a broader proposal: perhaps some forms of knowledge should be represented as processes whose outputs evolve as evidence accumulates.

That philosophical ambition is worth retaining. The proposed solution to the halting problem, however, does not decide whether an arbitrary program will eventually halt. Its initial negative output is not justified as a final answer. Once that defect is corrected, the construction becomes a useful example of semidecision and time-indexed observation.

The distinction is central to this revision: a fact about what a computation will eventually do is not the same thing as what an observer can establish at a particular finite time.

## The halting problem

Fix a formal model of computation. The halting problem asks whether an arbitrary program, supplied with an arbitrary input, eventually reaches a halting state.

Let:

```text
HALT = { (M, x) : program M eventually halts on input x }
```

A decision procedure for this problem would have to halt on every valid pair and return the correct yes-or-no answer. The halting problem is undecidable: no such total algorithm exists for all program-input pairs. The standard proof is a diagonal argument, not merely a consequence of two processes competing for the same execution thread. [Immerman, “Computability and Complexity,” §§2.2–2.4](https://plato.stanford.edu/archives/win2021/entries/computability/).

This result is a statement about the limits of a precisely specified computational model. It does not show that every particular program is difficult to analyze, nor that no program's termination can ever be proved. Many individual programs can be shown to halt or diverge by direct reasoning, static analysis, invariants or other methods. The impossibility concerns a single general decision procedure that works for every program and input.

## What finite observation can establish

The original essay describes an asymmetric situation: when a process halts, its termination can be observed; when it does not halt, execution continues. The intuition is sound, but the proposed interpretation of an initial negative answer is not.

For a program M, input x and finite step bound t, define:

```text
H_t(M, x) := “M(x) has halted within its first t steps.”
```

This bounded question is decidable: simulate at most t steps and inspect the result. Its elementary properties are:

```text
H_t(M, x)  =>  H_(t+1)(M, x)

M(x) eventually halts  <=>  there exists t such that H_t(M, x)

M(x) never halts         <=>  for every t, not H_t(M, x)
```

The first property is monotonic: once termination has been observed, later observations do not undo it. But the failure of H_t at a particular finite t establishes only that the program has not halted by that bound. It does not establish that the program will never halt. A program that halts at step t+1 is indistinguishable, through step t, from one that continues forever.

## Correcting the proposed procedure

The inherited three-step sketch first outputs “no,” runs the process, and later outputs “yes” if execution returns. If “no” is intended as a final answer, the procedure is wrong whenever the process eventually halts. If “no” is instead a provisional observation meaning “not yet observed to halt,” the construction is coherent, but it no longer decides the halting problem.

A corrected monitor can be described as follows:

```text
monitor(M, x):
    simulate M(x), one step at a time
    after each finite step t:
        if the simulation has halted:
            report HALTED
            stop
        otherwise:
            report NOT YET HALTED BY STEP t
            continue
```

The monitor reports a true bounded observation at each finite stage. If the simulated program halts, the monitor eventually reports that fact. If it does not halt, the monitor continues indefinitely and never reports a final negative verdict.

This is a semidecision procedure for the halting set: every positive instance is eventually recognized, while negative instances need not produce a terminating answer. In computability terminology, the halting set is recursively enumerable but not decidable; the complementary set is not recursively enumerable. [Immerman, §§2.3–2.4](https://plato.stanford.edu/archives/win2021/entries/computability/).

The original idea therefore survives in a more limited form. Its initial “no” becomes a time-indexed status report, and its later “yes” becomes an observed event. What disappears is the claim that nontermination has been conclusively identified.

## The execution-thread explanation

The inherited account emphasizes that the process and the observer share an execution context, so a nonterminating process starves the observer of an opportunity to reason. This is an intuitive picture of one implementation, not the foundation of the undecidability result.

A universal simulator can execute a target program one step at a time and inspect its simulated state after every step. If the target halts, the simulator detects it. If the target never halts, the simulation continues without reaching a final negative answer. The difficulty is not that observation is physically impossible; it is that no finite observation provides a general certificate of future nontermination.

This distinction matters because it replaces a scheduling explanation with the mathematical distinction between recognition and decision.

## A process-shaped answer and the line metaphor

The original essay asks that the form of a solution match the form of the problem. It describes computation as line-shaped and criticizes the demand for a point-like answer. The metaphor is evocative, but no topological space, topology or theorem is specified in the source.

The corrected construction gives the metaphor a precise temporal interpretation. A computation has a sequence of finite prefixes. At each prefix, an observer can report what has happened so far. Some properties are confirmed by a finite event; others concern the entire unbounded future.

This suggests a useful distinction between:

1. **Object-level proposition:** whether the computation eventually halts.
2. **Time-indexed observation:** whether it has halted by step t.
3. **Epistemic state:** what an observer is warranted in asserting after seeing the first t steps.
4. **Output policy:** whether the system reports a provisional status, a positive event, a timeout or an explicitly unresolved result.

These layers should not be collapsed. The object-level proposition does not change merely because the observer learns more. What changes is the observer's evidence and justified report.

## Formal tools, axioms and the meaning of paradox

The inherited essay also argues that mathematical and logical tools are human constructions and should remain open to revision. Its polemic against treating formal systems as sacred can be retained, with an important qualification.

A formal system is specified by its language, axioms and inference rules. Those choices can be questioned or replaced. But once a system is fixed, its consequences are constrained by those rules. Changing the axioms changes the system under discussion; it does not retroactively invalidate a correct derivation within the original system.

The essay uses “paradox” broadly for a proposition that resists resolution within a chosen framework. A more careful account distinguishes paradox, contradiction, undecidability and incompleteness. An undecidable sentence may be independent of a particular formal theory without being a contradiction or a paradox in the ordinary sense. The halting problem is an undecidability result about a class of computations, not a paradox produced merely by an overly rigid vocabulary.

The inherited discussion of Platonism is best read as a polemical interpretation of mathematical tool-reverence, not as an established history of Plato's philosophy or a description of all mathematical realists. The more durable question is whether commitment to a mathematical ontology requires treating current formal tools as immutable. The essay offers a reason to investigate that question, not a demonstrated answer.

## Probability, confidence and truth

The original essay next compares process-dependent truth with probability and statistical confidence. The comparison points toward an important topic—how conclusions are warranted under uncertainty—but it needs more precise distinctions.

A confidence level belongs to a statistical procedure evaluated under a model and its assumptions. It is not, without further argument, a degree to which a proposition is true. A probabilistic forecast, a confidence statement, a logical truth claim and a monitor's report about a finite execution prefix answer different questions.

A process-sensitive epistemology should therefore specify what changes over time: the underlying state of the world, the available evidence, the observer's confidence, or the rule used to issue a decision. Tolerating uncertainty is not the same as relaxing truth conditions.

## The CAP theorem is not a theory of truth

The inherited essay invokes the CAP theorem as an example of correctness that can be understood through an evolving process. The connection is suggestive at the level of temporal systems, but the theorem does not establish that claim.

Gilbert and Lynch formalize a trade-off in distributed systems among consistency, availability and partition tolerance. In their model, consistency concerns the correctness of responses to operations on a shared object, availability requires requests eventually to receive responses, and partitions can prevent communication among servers. The result is a systems impossibility theorem under specified assumptions—not a theory of semantic truth or probabilistic correctness. [Gilbert and Lynch, 2002](https://doi.org/10.1145/564585.564601).

Their later discussion places CAP within the broader distinction between safety properties (“nothing bad happens”) and liveness properties (“something good eventually happens”). This provides a more defensible connection to the present essay: a process can be evaluated through both properties, and some unreliable systems cannot guarantee both simultaneously. It still does not follow that truth itself is approximate or that CAP supplies a solution to the halting problem. [Gilbert and Lynch, 2012](https://doi.org/10.1109/MC.2011.389).

Eventual consistency is also a distinct distributed-systems concept. It should not be used as a synonym for the CAP theorem or for the eventual recognition of a halting computation.

## A more precise research program

The corrected essay suggests a research program about the temporal structure of evidence and assertion. Its initial questions are:

- Which propositions can be confirmed by a finite event, and which require reasoning about an unbounded future?
- How should an observer represent “not yet observed,” “observed,” “timed out” and “undetermined” without conflating them?
- When does new evidence monotonically refine a conclusion, and when must earlier interpretations be revised?
- How do statistical uncertainty, formal proof, runtime observation and distributed-system guarantees differ?
- Can a general framework describe the evolution of epistemic warrant without confusing it with the truth value of the proposition?

A first formal model could represent an observation history as a sequence of finite prefixes and define an assertion protocol over those prefixes. The halting monitor is a simple test case: it has a sound positive report and no general terminating negative report. More complex cases would require explicit assumptions about the observation process, evidence model and permitted revisions.

This program is related to computability, temporal logic, program verification, epistemic logic and distributed systems. Its originality and scope remain to be assessed against those literatures.

## Conclusion

The original claim that the halting problem can be solved by replacing a point answer with a process does not survive formal scrutiny. The more interesting insight is narrower: a system can communicate accurate, progressively refined observations without pretending that every unresolved question already has a final answer.

The distinction between a proposition, its finite observations and the policy used to report it is a promising foundation for further inquiry. It preserves the essay's central dissatisfaction with overly rigid answer formats while respecting the mathematical limits that motivated the discussion.

## References

- Immerman, Neil. “Computability and Complexity.” *The Stanford Encyclopedia of Philosophy*, Winter 2021 Edition, §§2.2–2.4. [Stable archived entry](https://plato.stanford.edu/archives/win2021/entries/computability/).
- Gilbert, Seth, and Nancy Lynch. “Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services.” *ACM SIGACT News* 33, no. 2 (2002): 51–59. [https://doi.org/10.1145/564585.564601](https://doi.org/10.1145/564585.564601).
- Gilbert, Seth, and Nancy Lynch. “Perspectives on the CAP Theorem.” *Computer* 45, no. 2 (2012): 30–36. [https://doi.org/10.1109/MC.2011.389](https://doi.org/10.1109/MC.2011.389).

## Related research record

The historical mathematical question is separately registered as [ZET-0001 — Truth as Process](https://github.com/sguzman/zetesis/tree/main/problems/ZET-0001) in the Zetesis problem archive. Its current status is paused; the registry records intake and archive listing only, with no research execution authorized. This Noetica article is an editorial reconstruction, not a resumption of that investigation. Any future formalization or experimental work must be separately authorized and coordinated with the Zetesis record.

## Editorial provenance

This is an AI-assisted editorial reconstruction of the inherited essay. The original Markdown and its content-equivalent Org-mode source are preserved separately with their original Git blob hashes. The corrected halting-problem account and distinctions concerning CAP are supported by the references above. The broader process-sensitive epistemology remains a proposal, not an established theory. No proof-assistant verification, independent peer review or comprehensive literature review has been performed.

## Bounded formal review — 2027-01-01

AI-assisted check of the halting argument. Assume a standard effective encoding of programs and inputs and suppose a total correct decider H exists. Construct D on input e to run H on program e with input e. If H says the program halts, D loops. Otherwise D halts. Run D on its own code d. If H(d, d) says it halts, D loops. If H(d, d) says it does not halt, D halts. Both cases contradict correctness.

For any fixed finite t, simulating at most t steps decides whether a halt occurred by t. Once observed, the halt remains observed at every larger bound. A negative bounded observation does not decide the unbounded question.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0046-C01 | derived | The constructed D contradicts either answer H gives on its own code. | General halting decision | Programs admit effective self-input and H is total and correct. | Restricted program classes can have decidable termination. | This argument does not determine a particular program's behavior. |
| ART-0046-C02 | derived | Finite simulation decides H_t and preserves positive observations at later bounds. | Bounded observation | Each simulated step is effective. | A program may halt after the current bound. | A timeout supplies no general negative certificate. |
