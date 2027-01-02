# A History of Functional Analysis

## 1. Scope

Functional analysis studies spaces of functions and operators between them. Norms, inner products and topologies provide different notions of convergence.

## 2. Integral equations

Questions about integral equations encouraged the study of operators on infinite-dimensional spaces. The choice of space affects existence and convergence.

## 3. Axiomatic spaces

Banach spaces are complete normed vector spaces. Hilbert spaces are complete inner-product spaces. Every Hilbert space has a norm induced by its inner product.

## 4. Operators

Bounded linear operators are continuous. Differential operators may be unbounded and require explicit domains.

## 5. Quantum mechanics

Hilbert-space methods represent states and observables in quantum theory. Self-adjointness and spectral theory require care with domains.

## 6. Applications and limits

PDE methods use weak formulations and estimates. The Navier–Stokes existence and smoothness problem illustrates that a functional framework does not settle every question.

## 7. Research plan

Check historical priority against original publications and compare editions of the cited textbooks.

## References and limits

- https://www.claymath.org/millennium/navier-stokes-equation/
- [Legacy report](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/a-history-of-functional-analysis/main.md)

Draft recovered as a selective historical survey. Clay overview checked for the Navier–Stokes problem; primary historical texts remain unaudited.

## Bounded mathematical review — 2027-01-01

AI-assisted checks of linear-operator examples. If a linear map T between normed spaces satisfies ||Tx|| ≤ M||x|| for all x and some finite M, then ||Tx − Ty|| ≤ M||x − y||. This proves continuity. Conversely, continuity at zero and scaling give such a bound for a linear map defined on the whole normed domain.

For differentiation D on C¹([0,1]) with the supremum norm, take f_n(x) = x^n. Then ||f_n||∞ = 1 and ||Df_n||∞ = n for n ≥ 1. No finite bound M works for all n. The conclusion changes if the domain is equipped with a norm that also controls its derivative.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0100-C01 | derived | The norm inequality for T(x) − T(y) follows from linearity. | Bounded linear maps | Both spaces are normed and T has a finite bound. | Continuity of a nonlinear map does not imply this linear bound. | This is a general argument, not an application audit. |
| ART-0100-C02 | derived | The functions x^n have norm one while their derivatives have norm n. | Differentiation with supremum norms | D maps C¹([0,1]) to C([0,1]). | A stronger domain norm changes the boundedness question. | No unbounded spectral theorem was checked. |
