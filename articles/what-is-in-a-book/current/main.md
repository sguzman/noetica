# What Is in a Book?

## The verbal book and its identity

The inherited essay begins with a thesis: books are fungible insofar as different verbal expressions can convey the same intellectual content. It distinguishes the physical artifact from the verbal book and asks whether the latter can be understood through an identity independent of its particular wording.

The thesis requires distinctions. Two physical copies of the same edition may be interchangeable for reading while differing as historical artifacts. Two translations may communicate substantially similar propositions without preserving identical literary effects. Two books may teach the same theorem while offering different explanations, assumptions or proofs. Fungibility therefore needs a specified purpose and criterion of equivalence.

## Typed tuples and bibliographic identity

The original proposal identifies a book by a tuple of author, title and edition. A Cartesian product of these categories describes a space of possible records. It does not, by itself, prove that the tuple uniquely identifies every work or manifestation. Different translations, revisions and publications can share these fields.

A record can be refined by adding relevant attributes, such as language or version. The appropriate attributes depend on whether the object being identified is a work, a particular text or a physical manifestation. The original analogy with linear combinations of typed attributes would require an independently defined vector-space structure; categorical attributes do not automatically form such a space.

Bibliographic identity and semantic equivalence are thus distinct problems.

## Authorial intention and textual constraint

The inherited essay initially grounds a book's identity in authorial intention, then reverses the direction of analysis by treating the words themselves as the primary phenomena. This reversal is retained as a tension rather than resolved by stipulation.

Intention can constrain interpretation, but the text may underdetermine intention. Conversely, a reader may derive an interpretation that the author did not anticipate. A translation may preserve one aspect of intended meaning while changing another.

The original reference to Foucault is retained in the immutable source as a bibliographic lead, not a verified account of his position. A subsequent literature review must establish the relevant texts and distinguish their arguments from this essay's proposal.

## Ambiguity as a space of interpretations

The original essay proposes that words progressively narrow a space of possible meanings. A conditional mathematical model makes the premise explicit.

Let U be a fixed universe of candidate interpretations. For each item of evidence e, let C(e) be the subset of U consistent with that evidence. If the context and interpretation universe remain fixed, a collection E of evidence yields the admissible set

    A(E) = intersection of C(e) over e in E.

Adding evidence cannot enlarge this intersection. Intersection is associative, commutative and idempotent. These properties follow from the chosen construction, rather than from a general theorem about natural language.

The model is limited: ordinary interpretation may revise earlier assumptions, introduce new readings, or change the relevant context. Under such conditions the fixed-universe premise can fail. For example, the words following an initially ambiguous expression may reveal that its earlier apparent interpretation was inappropriate. A general theory of ambiguity must explain such revisions rather than merely assume monotonic narrowing.

## Fungibility as a relative equivalence

For a specified purpose p, suppose a mapping M_p assigns to each text its relevant semantic representation. Define two texts to be equivalent when their representations under M_p are equal.

This relation is reflexive, symmetric and transitive by the properties of equality, provided the mapping is well-defined. It partitions the domain into equivalence classes. This is a possible formalization of the essay's fungibility thesis, not evidence that such a mapping can be constructed adequately for unrestricted natural language.

Approximate similarity is a different relation: a fixed distance threshold need not yield transitivity. A metric analogy, such as that in the original essay, therefore requires additional assumptions before it supports a quotient construction.

## Towards an abelian algebra of epistemology

The original essay seeks a representation of truth less dependent on the order of words. This aspiration should distinguish the order of linguistic expressions from the order of operations on a semantic representation.

Ordinary word order can change meaning: "Alice admires Bob" and "Bob admires Alice" contain the same words but express different relations. An order-independent collection of unstructured words cannot generally preserve these distinctions.

One can instead retain argument roles inside structured propositions, and then aggregate those propositions as constraints. For example, Admire(Alice, Bob) differs from Admire(Bob, Alice), while the intersection of the sets of interpretations satisfying two such propositions is independent of the order in which the constraints are combined.

This is a restricted illustration of the proposed commutative epistemic operation. It does not establish a general commutative algebra of truth. Commutativity of an operation also does not imply commutativity of every operation in a mathematical system. If the original term "abelian algebra" is to become a formal theory, the carrier, operations, identity laws and any desired additional structure must be specified.

The model leaves open the original philosophical question of whether distinct culturally situated expressions can converge on objective truths. Equality of chosen representations does not establish that those representations are true.

## Preliminary assessment

| Proposition | Status and limitation |
| --- | --- |
| Books may be interchangeable for specified intellectual purposes. | Conceptual hypothesis; criterion and domain must be stated. |
| Author, title and edition always uniquely identify books. | Not established; bibliographic counterexamples and additional fields require study. |
| Additional evidence narrows admissible interpretations. | Derived for the fixed-universe intersection model only. |
| Order-independent operations can aggregate structured constraints. | Derived for set intersection; not a general result about language. |
| An algebra of truth can capture the intended meaning of unrestricted texts. | Open research proposal; no construction or novelty claim established. |

## Open questions

The next investigation should distinguish text identity from work identity and semantic equivalence, compare the proposed models with existing scholarship, and identify concrete cases where equivalence fails. It should also ask whether the formalization preserves the original aspiration toward truth rather than reducing it to agreement between representations.

This is an AI-assisted editorial reconstruction of the inherited essay. The fixed-universe and purpose-indexed models are new explanatory scaffolding, not formal systems already established by the original author. No external literature, independent review or proof-assistant verification was performed.

## Source

- Salvador Guzman, [What Is in a Book?](https://github.com/sguzman/articles/blob/c264c26cdfbeb55fbaa230ab47a3875710cee183/data/done/what-is-in-a-book/output/what-is-in-a-book.md), inherited manuscript and metadata dated February 11, 2026; full Markdown inspected.

## Bounded formal review — 2027-01-01

AI-assisted check of the proposed models. These are consequences of their definitions.

For a fixed universe U and fixed sets C(e), let A(E) be the intersection of C(e) over e in E. If E is contained in F, then any element of A(F) satisfies every constraint in E. Thus A(F) is contained in A(E). Changing C or U can invalidate this conclusion.

For a fixed purpose p and a well-defined mapping M_p, equality of M_p values is reflexive, symmetric and transitive. A distance threshold can fail transitivity. On the real line, with threshold 1, 0 is close to 1 and 1 is close to 2, while 0 is not close to 2.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0045-C01 | derived | Every member of the larger intersection satisfies the constraints of the smaller one. | Fixed-universe model | The sets and context do not change. | New interpretations can be introduced in actual reading. | The model does not establish how readers interpret texts. |
| ART-0045-C02 | derived | Equality of mapped representations is an equivalence relation. | Purpose-relative model | M_p is a function with a fixed codomain. | Approximate similarity need not be transitive, as the example shows. | No adequate semantic mapping for all texts was constructed. |
