# Topology: From Early Precursors to Modern Research

## 1. Precursors

Euler's work on connectivity and polyhedra is often presented as a precursor. Modern terminology can obscure differences in the original problems.

## 2. Spaces and continuity

A topology specifies open sets. Continuity can be defined by inverse images of open sets. Different spaces can share properties while remaining nonhomeomorphic.

## 3. Algebraic methods

Homology associates groups to spaces through chain complexes. The identity that successive boundary maps compose to zero makes homology quotients possible.

## 4. Manifolds

A manifold locally resembles Euclidean space of a fixed dimension. Smooth and topological manifolds carry different structures.

## 5. Geometry and applications

Geometric topology studies spaces with additional geometric questions. Computational topology studies algorithms and data representations of topological information.

## 6. Limits

The history is selective. Verify theorem statements, attribution and examples, particularly where several branches use similar language.

## References and limits

- https://stacks.math.columbia.edu/tag/010V
- https://stacks.math.columbia.edu/tag/00LO
- [Legacy report](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/topology/main.md)

Modern algebraic references checked for complexes and Ext. Historical chronology and advanced frontier claims require primary-text review.

## Bounded mathematical review — 2027-01-01

AI-assisted checks of two basic examples. For an oriented triangle with vertices v0, v1 and v2, the boundary of [v0,v1,v2] is [v1,v2] − [v0,v2] + [v0,v1]. Taking the boundary again gives (v2 − v1) − (v2 − v0) + (v1 − v0) = 0.

On a set with at least two points, the discrete topology contains every subset. A map from that set into any topological space is continuous because every inverse image is open. The conclusion depends on the topology of the domain.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0099-C01 | derived | The vertex terms cancel in the triangle calculation. | Simplicial boundary | Orientations and signs are as displayed. | Reversing an orientation changes the corresponding signs. | The example is not a proof for all chain models. |
| ART-0099-C02 | derived | The inverse image of each open target set is a subset of the discrete domain. | Continuity example | The domain has the discrete topology. | The same function can fail to be continuous with a different domain topology. | Historical chronology remains unchecked. |
