# The Making of Linear Algebra

## 1. Linear systems

Elimination methods solve systems by transforming equations. Historical procedures often preceded the modern language of matrices.

## 2. Matrices and determinants

Determinants and matrix operations developed through different problems. Matrix multiplication represents composition of linear maps in chosen bases.

## 3. Vector spaces

Abstract vector spaces separate linear structure from particular coordinate representations. Bases connect vectors to coordinate tuples.

## 4. Spectral questions

Eigenvalues describe scalar action on eigenvectors. Not every operator has a basis of eigenvectors over a chosen field.

## 5. Infinite dimensions

Function spaces extend linear ideas beyond finite matrices. Convergence and operator domains introduce additional questions.

## 6. Numerical work

Computational methods must account for conditioning and rounding. Historical milestones in computing need dated implementation records.

## 7. Limits

The chronology and attribution list require verification against original texts.

## References and limits

- https://stacks.math.columbia.edu/tag/010V
- [Legacy report](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/linear-algebra-history-report/main.md)

Draft recovered as a history of linear algebra. Distinct from ART-0081's broader algebra survey. Stacks complexes reference checked for terminology context; original historical sources remain pending.

## Bounded historical review — 2027-01-01

AI-assisted review of a historical primary text. The modern terminology below is retrospective.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0102-C01 | supported | [Cayley’s 1858 memoir](https://www.jstor.org/stable/108649) explicitly develops matrix algebra, including multiplication. | Matrix operations | The [facsimile](https://mathsmartinthomas.wordpress.com/wp-content/uploads/2017/02/cayleymatrices.pdf) is read in its historical notation. | Earlier work on determinants and linear systems predates the memoir. | No comprehensive priority claim is made. |
| ART-0102-C02 | supported | The [memoir](https://www.jstor.org/stable/108649) states a matrix polynomial identity and develops a two-by-two case. | Historical theorem | The statement is interpreted in modern terms as the Cayley–Hamilton identity. | A worked special case does not constitute a modern general proof. | The full proof history and later formulations remain unchecked. |
| ART-0102-C03 | derived | Direct multiplication proves the stated two-by-two identity over a commutative field. | Two-by-two matrices | Scalar multiplication commutes with matrix entries. | The calculation does not prove the general case. | Historical notation and priority require separate analysis. |

## A two-by-two identity — 2027-01-02

Let A be the matrix with rows (a, b) and (c, d), over a commutative field. Direct multiplication gives A² with rows (a² + bc, ab + bd) and (ac + dc, bc + d²). Subtracting (a + d)A and adding (ad − bc)I makes all four entries zero. The characteristic polynomial t² − (a + d)t + (ad − bc) therefore annihilates this matrix.

For example, if A has rows (1, 2) and (3, 4), then A² − 5A − 2I = 0. This verifies the modern two-by-two case. The general theorem and historical priority require separate arguments.

