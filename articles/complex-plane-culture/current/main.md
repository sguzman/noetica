# Imagining the Imaginary: A Cultural and Intellectual History of the Complex Plane

## Algebraic origins

Complex numbers emerged from algebraic problems before their geometric interpretation became widely accepted. Sixteenth-century work on cubic equations, notably Rafael Bombelli's algebra, demonstrated the usefulness of calculations involving square roots of negative numbers even when the desired solutions were real. Descartes's terminology of imaginary roots reflected an historical distinction, not a mathematical inconsistency.

Euler's eighteenth-century work connected exponential and trigonometric functions. In modern notation, Euler's formula states that exp(iθ) = cos θ + i sin θ. Euler used the notation i for the imaginary unit in a manuscript presented in 1777, later than his 1748 *Introductio in analysin infinitorum*. D'Alembert and other mathematicians investigated the roots of polynomials, contributing to the development of the fundamental theorem of algebra.

## Geometric representation

Caspar Wessel presented a geometric treatment in 1797, published in 1799. Jean-Robert Argand independently published a geometric interpretation in 1806, and Gauss's work helped establish its acceptance in the nineteenth century. The resulting representation identifies a complex number a + bi with the point (a, b) in a real plane.

| Operation | Geometric interpretation |
| --- | --- |
| Addition | Vector addition |
| Modulus | Distance from the origin |
| Multiplication by i | Counterclockwise quarter-turn |
| Multiplication by a nonzero complex number | Rotation and scaling |

This representation connects algebra with geometry: multiplication combines magnitudes multiplicatively and arguments additively, modulo a full turn. The geometric model does not settle philosophical questions about mathematical existence, but it gives complex arithmetic a concrete and internally consistent interpretation.

## Complex functions and physical models

Cauchy, Riemann and Weierstrass contributed to the nineteenth-century development of complex analysis. A holomorphic function is complex differentiable throughout an open domain; this is a stronger condition than ordinary real differentiability. Cauchy's integral formula and related results connect local analytic behavior with integrals over suitable contours.

Riemann surfaces extend the geometric approach by allowing functions such as logarithms and square roots to be treated as single-valued on suitable surfaces. They illustrate how the geometry associated with complex numbers can become an object of mathematical study in its own right.

In planar potential theory, real and imaginary parts of holomorphic functions are harmonic. Conversely, harmonic functions admit harmonic conjugates locally, with global existence subject to conditions on the domain. These relationships support methods for idealized two-dimensional fluid flow and electrostatics. The utility of complex analysis depends on the assumptions of the physical model rather than on a universal correspondence between arbitrary physical fields and holomorphic functions.

## Electrical engineering and oscillation

Nineteenth-century electrical engineering provided a practical setting for complex arithmetic. A sinusoidal voltage V cos(ωt + φ) can be represented as the real part of V exp(iφ) exp(iωt). At a fixed angular frequency, the phasor V exp(iφ) retains amplitude and phase while suppressing the common time dependence.

Charles Proteus Steinmetz helped systematize and popularize complex methods for alternating-current calculations in the 1890s. Under linear steady-state assumptions, impedances allow circuit equations to be treated algebraically. The Smith chart, introduced in the twentieth century, uses a complex reflection-coefficient plane to represent impedance transformations graphically.

The significance of these methods is representational: complex numbers encode two coupled real quantities efficiently. In classical circuit models, observable voltages and currents remain real.

## Quantum mechanics

The complex wave function acquired a different role in twentieth-century quantum theory. Standard quantum mechanics represents pure states by rays in a complex Hilbert space. Relative phases influence interference, whereas the global phase of a state vector does not change its physical predictions.

The distinction between complex and real formulations requires care. Renou and colleagues proposed a network test in 2021 that separates standard complex quantum theory from a specified real-Hilbert-space theory under independent-source assumptions. Optical and superconducting experiments published in 2022 tested this distinction. These results constrain particular alternative theories; they do not exclude every representation of complex arithmetic by real coordinates or establish a metaphysical conclusion about numbers. In 2026, Barrios Hita and colleagues proposed a real-valued formulation that reproduces multipartite quantum predictions by adopting a different composition postulate. Their conclusion concerns the formalism they construct. This illustrates why the experimental distinction depends on the structural assumptions of the competing theories, rather than on the choice of scalar notation alone.

## Computation and visual culture

The investigations of Gaston Julia and Pierre Fatou in the early twentieth century established foundations for complex dynamics. Later computer graphics made the behavior of iterated complex functions accessible to wider audiences.

For the quadratic family f(z) = z² + c, the Mandelbrot set consists of parameters c for which the orbit starting at z = 0 remains bounded. For a fixed c, the filled Julia set consists of initial points whose orbits remain bounded; its boundary is the Julia set. The parameter plane and dynamical plane therefore represent different mathematical objects.

Computer-generated images of the Mandelbrot set became prominent in mathematical popularization during the 1980s. Their cultural significance arises partly from the contrast between a short iterative rule and intricate boundary geometry. Visualizations depend on finite numerical sampling and coloring conventions; they are representations of the mathematical objects, not exact images of every detail.

Complex arithmetic also became important in digital signal processing. Discrete Fourier transforms represent sampled signals by frequency components with amplitudes and phases. Fast Fourier transform algorithms accelerate these computations, while pole-zero diagrams describe the behavior and stability of suitable linear systems. These applications illustrate the continuing practical importance of complex representations without implying that every computational system requires complex numbers.

## Contemporary extensions

A pure qubit state is represented by a normalized vector in a two-dimensional complex Hilbert space, modulo global phase. The Bloch sphere represents the resulting pure-state space, and unitary gates transform quantum states. This geometry extends the familiar interpretation of complex phase without identifying the entire qubit state with a single unrestricted complex number.

Complex-valued representations also occur in machine learning. RotatE, introduced in 2019, models knowledge-graph relations through componentwise rotations of complex embeddings. This is a particular modeling choice with algebraic advantages for certain relation patterns, not evidence of universal superiority over real-valued models.

The complex plane is also the simplest example of a complex vector space. Higher-dimensional complex spaces and complex manifolds extend its algebraic and geometric structures. These generalizations have their own mathematical assumptions and should not be conflated with a two-dimensional visualization.

## Conclusion

The historical development of complex numbers shows how changes in representation can expand the uses of a mathematical structure. Algebraic calculations preceded widespread geometric interpretation; complex function theory subsequently supplied rigorous analytic tools; engineering and physics adapted those tools to specific models; and computation made complex dynamics visually accessible.

The cultural importance of the complex plane lies in these connections between abstraction, representation and application. Its practical success does not resolve philosophical disputes about mathematical existence, but demonstrates the explanatory and computational value of a consistent mathematical extension.

## Related research

The companion report *Complex Analysis as a Universal Canvas* considers complex-analytic methods across mathematical disciplines. Its methodological focus differs from the historical and cultural focus here.

## References

- MacTutor History of Mathematics, [Leonhard Euler](https://mathshistory.st-andrews.ac.uk/Biographies/Euler/).
- MacTutor History of Mathematics, [Jean-Robert Argand](https://mathshistory.st-andrews.ac.uk/Biographies/Argand/).
- MacTutor History of Mathematics, [Caspar Wessel](https://mathshistory.st-andrews.ac.uk/Biographies/Wessel/).
- MacTutor History of Mathematics, [Rafael Bombelli](https://mathshistory.st-andrews.ac.uk/Biographies/Bombelli/).
- Ryan Eagan, [A Brief History of Complex Analysis in the 19th Century](https://sites.udel.edu/reagan/2024/02/28/a-brief-history-of-complex-analysis-in-the-19th-century/).
- Lars V. Ahlfors, *Complex Analysis*, third edition, McGraw-Hill, 1979.
- A. E. A. de Araújo and D. A. V. Tonidandel, [Steinmetz and the Concept of Phasor: A Forgotten Story](https://doi.org/10.1007/s40313-013-0030-5), *Journal of Control, Automation and Electrical Systems* 24, 388–395 (2013).
- M.-O. Renou et al., [Quantum theory based on real numbers can be experimentally falsified](https://www.nature.com/articles/s41586-021-04160-4), Nature, 2021.
- [Testing Real Quantum Theory in an Optical Quantum Network](https://doi.org/10.1103/PhysRevLett.128.040402), Physical Review Letters, 2022.
- [Ruling Out Real-Valued Standard Formalism of Quantum Theory](https://doi.org/10.1103/PhysRevLett.128.040403), Physical Review Letters, 2022.
- P. Barrios Hita et al., [Quantum Mechanics Based on Real Numbers: A Consistent Description](https://journals.aps.org/prl/abstract/10.1103/4k13-sdjh), Physical Review Letters 136, 240202 (2026).
- Quanta Magazine, [The Quest to Decode the Mandelbrot Set](https://www.quantamagazine.org/the-quest-to-decode-the-mandelbrot-set-maths-famed-fractal-20240126/), 2024.
- John Milnor, *Dynamics in One Complex Variable*, third edition, [Princeton University Press](https://press.princeton.edu/books/paperback/9780691124889/dynamics-in-one-complex-variable), 2006.
- Z. Sun et al., [RotatE: Knowledge Graph Embedding by Relational Rotation in Complex Space](https://arxiv.org/abs/1902.10197), ICLR, 2019.


## Scoped claim assessment

Reviewed 2027-01-01 with AI assistance. The checks cover selected claims and source contexts. Independent specialist review remains outstanding.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
|---|---|---|---|---|---|---|
| ART-0029-C01 | supported | [MacTutor’s Wessel biography](https://mathshistory.st-andrews.ac.uk/Biographies/Wessel/) describes an early geometric representation of complex numbers. | Historical priority | The biography is used for the documented representation and chronology. | Later reception may differ from priority of discovery. | Wessel’s work and later independent treatments had different reception histories. |
| ART-0029-C02 | supported | Multiplication by i rotates a point a quarter-turn and multiplication by a nonzero complex number rotates and scales it. | Complex-plane arithmetic | The plane uses the usual complex multiplication and orientation. | Multiplication by zero collapses the plane. | The zero multiplier collapses the plane to the origin. |
| ART-0029-C03 | supported | For f(z) = z² + c, the Mandelbrot set tests the orbit of 0 while a filled Julia set tests initial points at fixed c. | Quadratic dynamics | The family is f(z) = z² + c and boundedness is defined over an infinite orbit. | Finite computations can misclassify near-boundary points. | Finite renderings approximate boundedness and can misclassify points near a boundary. |
| ART-0029-C04 | supported | [Renou et al.](https://www.nature.com/articles/s41586-021-04160-4) propose a distinction between complex quantum theory and a specified real formulation in a network. | Independent-source assumptions | The network comparison adopts the specified independent-source and composition assumptions. | Other real formulations may change those assumptions. | The result depends on composition and independence postulates. |
| ART-0029-C05 | supported | [Li et al.](https://doi.org/10.1103/PhysRevLett.128.040402) and [Chen et al.](https://doi.org/10.1103/PhysRevLett.128.040403) report experimental tests of real-valued formulations. | Optical and superconducting experiments | The experiments test the particular formulations and settings described by their authors. | They cannot rule out every real-coordinate representation. | The tests do not exclude all real-coordinate representations. |
| ART-0029-C06 | supported | [Barrios Hita et al.](https://doi.org/10.1103/4k13-sdjh) propose a real-number formulation with a different composition postulate. | 2026 formal proposal | The proposed real formulation uses the authors’ composition postulate. | Physical preference for that postulate remains open. | Whether its postulate is physically preferable remains a separate question. |

The imported text remains in `legacy/main.md`.
