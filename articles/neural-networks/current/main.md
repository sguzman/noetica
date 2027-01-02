# History of Neural Networks in Computing

## 1. Early models

Early computational models of neurons simplified biological processes into mathematical units. Their historical influence should be separated from modern training methods.

## 2. Learning and representation

Networks compose transformations with adjustable parameters. Training optimizes an objective using data, and generalization must be measured on held-out examples.

## 3. Backpropagation

Reverse-mode differentiation computes gradients through layered computations. Its mathematical role differs from the choice of optimizer or architecture.

## 4. Deep learning

Larger datasets, accelerators and training techniques supported new applications. Benchmark comparisons require matched datasets and evaluation procedures.

## 5. Regularization

Dropout randomly masks activations during training. Its effectiveness depends on the model and training setting.

## 6. Foundation models

Large pretrained models can be adapted to multiple tasks. Scaling alone does not guarantee reliability or eliminate evaluation and resource costs.

## 7. Limits

The chronology is selective. Verify dates, benchmark results and claims of priority against original papers.

## References and limits

- https://arxiv.org/abs/1207.0580
- [Legacy report](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/neural-networks/main.md)

Dropout paper abstract record checked. Historical priority, benchmark values and later model claims remain unverified.

## Claim review — 0.3.0

The paper presents dropout as a method for reducing co-adaptation of feature detectors. Its abstract record does not establish later benchmark performance. [Dropout paper](https://arxiv.org/abs/1207.0580).

Full experimental methods and broader historical chronology remain unchecked.

## Bounded historical review — 2027-01-01

AI-assisted review of selected papers. The chronology is selective and does not establish priority for every technique.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0097-C01 | supported | [McCulloch and Pitts](https://www.cs.cmu.edu/~cdm/resources/McCullochPitts1943.pdf) model neural activity using logical propositions in their 1943 paper. | Early formal model | The model abstracts neural events into simplified units. | Biological neurons have dynamics beyond the model. | This does not establish an exclusive origin for neural computation. |
| ART-0097-C02 | supported | [Rumelhart, Hinton and Williams](https://www.cs.toronto.edu/~hinton/absps/naturebp.pdf) describe weight adjustment by back-propagating errors in 1986. | Published learning procedure | The paper concerns learning representations in networks. | Earlier differentiation and learning work existed. | Priority across all applications of reverse differentiation was not assessed. |
| ART-0097-C03 | supported | [Krizhevsky, Sutskever and Hinton](https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf) report 15.3% top-five test error for an ensemble in ILSVRC 2012. | Competition result | The reported figure combines predictions from multiple networks. | It is not the error rate of a single model on arbitrary images. | The experiment was not independently replicated. |
