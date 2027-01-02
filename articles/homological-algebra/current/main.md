# The History and Impact of Homological Algebra

## 1. Origins

Homology associates algebraic invariants to spaces. Homological algebra abstracts constructions that compare objects through complexes and resolutions.

## 2. Complexes

A chain complex has maps d_n from C_n to C_(n-1) with d_(n-1)d_n = 0. Its homology is ker(d_n) / im(d_(n+1)). The condition ensures that the quotient is defined.

## 3. Resolutions and derived functors

A resolution replaces an object by a complex of suitable objects. Applying a functor and taking homology can expose its failure to be exact. Existence depends on the category and hypotheses.

## 4. Ext and Tor

Ext measures derived Hom and classifies suitable extensions in degree one. Tor measures derived tensor product. The base ring, module sides and variance matter.

## 5. Spectral sequences

A filtration can produce successive pages of groups with differentials. Convergence to a target requires hypotheses. An associated graded object may leave extension problems unresolved.

## 6. Derived categories

Derived categories invert quasi-isomorphisms. They organize complexes and derived functors while retaining distinctions that ordinary cohomology groups can lose.

## 7. Geometry and applications

Sheaf cohomology, duality and derived geometry use these methods in different settings. Each theorem requires its own assumptions about spaces, rings and finiteness.

## 8. Historical limits

The report traces a selective path through topology and algebra. Verify priority and dates against original papers. The Stacks Project is a mathematical reference for definitions, not evidence for all historical claims.

## References and limits

- https://stacks.math.columbia.edu/tag/010V
- https://stacks.math.columbia.edu/tag/012K
- [Legacy report and bibliography](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/homological-algebra/main.md)

Stacks Project complexes and filtered-complex spectral sequence sections checked. Historical attributions and advanced case studies need independent verification.

## Claim review — 0.3.0

A chain complex has successive differentials whose composition is zero. The Stacks Project gives definitions of complexes and their morphisms. [Stacks Project: complexes](https://stacks.math.columbia.edu/tag/010V).

Historical priority and advanced applications remain unchecked.

## Bounded mathematical review — 2027-01-01

AI-assisted checks of selected definitions. Let d_n map C_n to C_(n−1) and assume d_n d_(n+1) = 0. If y = d_(n+1)(x), then d_n(y) = 0. Hence im(d_(n+1)) is contained in ker(d_n), and the quotient defining H_n is well-defined.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0090-C01 | derived | The inclusion of boundaries in cycles follows from the displayed zero composition. | Chain-complex homology | The maps are homomorphisms of the relevant groups or modules. | A sequence of arbitrary maps need not be a complex. | This checks the definition, not a particular computation. |
| ART-0090-C02 | supported | The [Stacks Project treatment of filtered complexes](https://stacks.math.columbia.edu/tag/012K) gives spectral-sequence constructions and hypotheses. | Filtered complexes | Convergence is read with the hypotheses of the specific result. | A page or graded object alone need not identify the target object. | No application-specific convergence or extension problem was checked. |
