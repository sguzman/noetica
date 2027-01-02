# Structure and Layout of the Cryptocurrency Ecosystem

## Scope

The inherited May 2026 report treats cryptocurrency as a combination of financial markets, distributed computation, and operational infrastructure. This reconstruction retains its layered taxonomy, while treating security, economic performance and legal status as conditional on particular systems rather than universal properties. It is an architectural survey, not a current market census, investment recommendation, vendor evaluation or legal guide.

## A layered architecture

| Layer | Principal functions | Questions about dependencies |
| --- | --- | --- |
| Access | Wallets, signers, application interfaces | Who can authorize an operation? |
| Markets | Orders, matching, liquidity, financing, derivatives | Where does execution occur and who owes settlement? |
| Middleware | Node APIs, indexers, external data feeds, interoperability | Which services can delay, censor or misreport information? |
| Protocol | State transitions, consensus, execution, data availability | What rules define a valid update and when is it accepted? |
| Network | Peer communication, transaction relay and block distribution | How do network faults affect agreement and access? |

These layers are analytical categories rather than a mandatory physical stack. Custody and compliance cut across them. An exchange may settle trades internally without issuing a blockchain transaction for each trade, whereas a smart-contract exchange may execute and settle through the same state transition.

## Assets and access

The inherited distinction between native coins and issued tokens is a useful convention, not an exhaustive legal classification. Bitcoin and ether illustrate native assets; contracts or other protocol mechanisms can represent additional assets. A token may embody a technical balance, a governance mechanism or a claim on an issuer, but those properties should be examined separately. A representation of an asset does not necessarily confer the same rights as direct ownership.

Wallet software and signing devices manage the authorization of transactions rather than physically storing units of currency. Custody can involve direct control of credentials, delegated control or arrangements with shared authorization. The SEC investor bulletin on crypto custody distinguishes self-custody from third-party custody and identifies different responsibilities and risks. Neither arrangement eliminates all failure modes.

## Markets and liquidity

Centralized venues may maintain internal account balances, match orders and arrange withdrawals. Their precise custody, financing and clearing arrangements differ. Decentralized venues use protocol or contract rules for some execution and settlement functions; this does not establish that every component is decentralized or that every user retains uninterrupted control.

Order books express orders at specified prices and sizes. Automated market makers instead use a pricing rule and pools of assets. Liquidity is the ability to execute a transaction with tolerable cost and price impact, not simply historical trading volume. Arbitrage may connect markets, but transaction costs, timing, settlement and capital constraints limit that process.

OTC transactions, brokerage, financing, dated futures, perpetual contracts and exchange-traded products are distinct arrangements. Derivatives create contractual exposure rather than necessarily transferring the underlying asset. A September 2024 SEC bulletin on spot bitcoin and ether ETPs distinguishes these instruments from investment-company ETFs; the distinction is specific to the products and US framework discussed there. No current product eligibility or leverage terms are asserted here.

Transaction ordering links market structure with block production. Ethereum documentation describes maximal extractable value (MEV) in terms of opportunities associated with including, excluding and ordering transactions. Its existence does not establish that all ordering is harmful or that all protocols use the same builder/relay arrangements.

## Protocol and execution

Bitcoin transactions consume previously unspent outputs and create new outputs. A wallet's displayed balance aggregates accessible outputs. Ethereum instead represents accounts and associated state. These choices shape execution and verification but do not establish that either model is intrinsically superior.

Consensus and state validity are different concerns. Bitcoin uses proof of work and accumulated chain work; confirmations increase assurance without guaranteeing an absolute time-independent finality. Ethereum uses proof of stake and validator attestations with economic penalties under specified conditions. Byzantine fault tolerance describes properties under fault and network assumptions, not a mutually exclusive alternative to proof of stake.

Execution runtimes apply protocol rules to transactions. Ethereum's virtual machine is one example; other environments organize programs and shared state differently. Resource metering, scheduling and fees can price different scarce resources. Specific runtime and throughput comparisons require versioned documentation and representative benchmarks.

## Scaling, interoperability and external information

The distinction among scaling systems is best made through verification, settlement, data availability and governance.

| Design | Characteristic mechanism | Unresolved dependencies |
| --- | --- | --- |
| Optimistic rollup | State commitments with a mechanism to dispute invalid updates | Challenge access, data, upgrade authority and exit paths |
| Validity rollup | Proofs that constrain acceptance of state updates | Proof implementation, data availability and operational controls |
| Validium | Validity proof with transaction data kept outside the settlement chain | External data access and recovery |
| Sidechain | Separate consensus connected through interoperability mechanisms | Independent validator and bridge assumptions |

A validity proof does not itself guarantee that all data needed for reconstruction is accessible. Nor does settlement on a base chain eliminate risk from an implementation, sequencer or privileged upgrade mechanism. Ethereum's scaling and data-availability documentation provides the basis for these distinctions; no deployment-specific guarantees or withdrawal times are claimed.

Bridges may transmit verified messages or represent assets across systems. Their correctness depends on how source-chain events are authenticated and how destination-chain actions are authorized. Oracles supply external observations; their reliability depends on the sources, aggregation rules and response to stale or missing data. Neither mechanism can be assessed solely by the label used to market it.

## Nodes, access and observability

Full validation, historical storage, light verification, remote API service and indexing are distinct functions. A node may serve several of them. A full node need not retain every historical state forever; an archive configuration and a pruned configuration answer different storage requirements. Indexers provide query-oriented representations of data, which are useful but may lag or contain errors.

Peer-to-peer propagation and the ordering of pending transactions are protocol-dependent. Applications using remote APIs inherit availability and information-quality dependencies even if the underlying network continues operating. This is a reason to analyze infrastructure separately from consensus.

## Risk as a dependency map

| Domain | Failure mode to investigate |
| --- | --- |
| Custody | Credential loss, unauthorized signing, insolvency or inability to recover assets |
| Execution | Defective contracts, unexpected state transitions, privileged changes |
| Consensus | Reorganization, unavailable participation or compromised assumptions |
| Interoperability | Incorrect messages, unavailable data, failure of asset backing |
| External information | Stale, inaccurate or manipulated observations |
| Market arrangements | Counterparty failure, illiquidity, margin and settlement disputes |
| Service access | Unavailable APIs, inaccurate indexing, operational concentration |
| Issued assets | Reserve quality, redemption constraints and legal claims |

The matrix identifies questions rather than prescribing security controls or asserting measured failure probabilities. Stable-value representations deserve separate analysis of their stabilization mechanism, issuer obligations, collateral, redemption terms and market liquidity. An issuer's statement or attestation is not a universal guarantee of redeemability.

## Legal and institutional boundaries

The inherited report discusses custody, issuance, organized trading and AML requirements. Their legal treatment varies by activity, entity, instrument and jurisdiction. International policy frameworks are not automatically domestic law. A technical architecture does not establish a service's regulatory authorization or a user's legal protections.

This edition therefore omits jurisdiction-wide compliance instructions, current vendor status and reserve assertions. Those would require dated primary legal and institutional documents.

## Assessment and open questions

The layered model is a proposed explanatory taxonomy. Its central strength is that it makes it possible to identify which dependencies remain when a component is replaced or decentralized. It is not a quantitative claim that any arrangement is safer, cheaper or more efficient.

Future work should map a concrete transaction across layers, define observable failure conditions, distinguish independently verified data from provider statements, and compare architectures using stated metrics and versions. No empirical risk ranking, investment performance or operational security audit was performed.

## References and review depth

Targeted indexed documentation records inspected on 2026-12-12:

- [Bitcoin developer guide: Transactions](https://developer.bitcoin.org/devguide/transactions.html) and [Block Chain](https://developer.bitcoin.org/devguide/block_chain.html).
- [Ethereum: Proof of stake](https://ethereum.org/developers/docs/consensus-mechanisms/pos/) and [MEV](https://ethereum.org/developers/docs/mev/).
- [Ethereum: Scaling](https://ethereum.org/developers/docs/scaling/), [Optimistic rollups](https://ethereum.org/developers/docs/scaling/optimistic-rollups/), [Zero-knowledge rollups](https://ethereum.org/developers/docs/scaling/zk-rollups/), [Validium](https://ethereum.org/developers/docs/scaling/validium/) and [Data availability](https://ethereum.org/developers/docs/data-availability/).
- [SEC investor bulletin: Crypto asset custody basics](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0).
- [SEC investor bulletin: ETPs providing exposure to Bitcoin and Ether](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/ETPBulletinSeptember2024).

The original report and metadata remain available at the pinned source. This AI-assisted reconstruction uses a bounded source check, not a complete verification of the inherited citations or of all technical statements. Independent review is pending.

## Bounded source check — 2026-12-23

The [SEC custody bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0) distinguishes self-custody from third-party custody and notes access risks in both arrangements. The [September 2024 ETP bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/ETPBulletinSeptember2024) describes the bitcoin and ether products covered by that bulletin. These sources support the custody and product distinctions in this draft. They do not establish current product availability or assess any particular protocol's security.

### Assessment record

- Claim: ART-0062-C01, the source-specific statement in the bounded check above.
- Assessment: supported within the stated source scope.
- Rationale: SEC bulletins distinguish custody arrangements and describe the covered ETPs.
- Assumption: The product description is dated September 2024.
- Limitation or objection: The bulletins do not establish current availability or protocol security.
- Review: Noetica AI-assisted source review, 2026-12-23. Independent review pending.

## Worked transaction across layers — Bitcoin

The native P2WPKH example in [BIP 143](https://github.com/bitcoin/bips/blob/24e96e870fffaa257b465ce1f0370c14aac588e8/bip-0143.mediawiki) specifies a signed transaction with two inputs. Its first input spends a legacy P2PK output worth 6.25 BTC and its second spends a P2WPKH output worth 6 BTC. The example is a specification test case. No chain inclusion or current spendability has been established here.

| Layer | Observation and limit |
| --- | --- |
| Custody | Signing requires the relevant keys. The serialized transaction does not identify whether a person or a custodian controlled them. |
| Execution | The example has two outputs of 1.1234 BTC and 2.2345 BTC. Using the input values supplied by BIP 143 gives a fee of 8.8921 BTC. This unusually large fee belongs to the example. |
| Serialization | The signed bytes contain an empty witness for the legacy input and two witness items for the P2WPKH input. The transaction has 343 total bytes and 233 bytes without witness serialization. |
| Consensus | Validation requires the referenced outputs and applicable script and chain rules. Parsing the bytes alone does not establish validity or inclusion in a block. |
| Node policy | Bitcoin Core 29.0 documents a local mempool acceptance test. Its result depends on the node's state and policy. No node acceptance test was run for this example. |
| Settlement and access | Confirmation would require observing inclusion in a valid chain. The bytes alone establish no exchange account balance, legal entitlement or custodial arrangement. |

Under [BIP 141](https://github.com/bitcoin/bips/blob/24e96e870fffaa257b465ce1f0370c14aac588e8/bip-0141.mediawiki), the example's weight is 3 × 233 + 343 = 1,042 weight units. Its virtual size is the weight divided by four, rounded up, giving 261 virtual bytes. Double SHA-256 of the serialization without witness data gives transaction ID `e8151a2af31c368a35053ddd4bdb285a8595c769a3ad83e0fa02314a602d4609` in display byte order. The corresponding witness transaction ID from the full serialization is `c36c38370907df2324d9ce9d149d191192f338b37665a82e78e76a12c909b762`.

These sizes and hashes were calculated from the BIP's signed example with a local byte parser. [Bitcoin Core 29.0 decoderawtransaction](https://bitcoincore.org/en/doc/29.0.0/rpc/rawtransactions/decoderawtransaction/) documents the corresponding fields. [gettxout](https://bitcoincore.org/en/doc/29.0.0/rpc/blockchain/gettxout/) describes lookup of an unspent output, and [testmempoolaccept](https://bitcoincore.org/en/doc/29.0.0/rpc/rawtransactions/testmempoolaccept/) describes the local acceptance test. Neither RPC was run against a node in this review. The example does not establish security or suitability for any deployment.

The [regression check](https://github.com/sguzman/noetica/blob/main/tooling/test_bip143_example.py) reproduces the byte parsing, arithmetic and identifier calculations from the pinned signed example. The input values remain assumptions taken from BIP 143.

## Comparison with an Ethereum type-2 transaction

[EIP-2718](https://eips.ethereum.org/EIPS/eip-2718) defines a typed envelope. [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559) specifies type 2 and its fee fields. Consider a hypothetical ordinary type-2 transaction with a block base fee of 30 gwei per gas, a maximum fee of 32 gwei per gas and a maximum priority fee of 3 gwei per gas. Assume a gas limit of 30,000 and charged gas of 21,000. The example excludes blob fees and other transaction types.

The effective priority fee is min(3, 32 − 30) = 2 gwei per gas. The effective gas price is 32 gwei per gas. The execution fee is 21,000 × 32 = 672,000 gwei, or 0.000672 ETH. Of this amount, 0.000630 ETH is burned as the base fee and 0.000042 ETH is the priority payment. The gas limit is an upper bound on gas consumption, and the maximum fee is a price cap. Neither is the amount necessarily charged.

| Layer | Observation and limit |
| --- | --- |
| Custody | A valid signature authorizes the transaction under the applicable rules. It does not identify the beneficial owner. |
| Execution | The sender's nonce, balance and execution state must satisfy the applicable rules. The charged gas is an assumption here. |
| Fees | A maximum fee below the block base fee fails the type-2 inclusion condition. A higher priority cap cannot overcome the total fee cap. |
| Consensus | Inclusion and finalization require separate observations of the chain. Ethereum's proof-of-stake documentation describes checkpoint voting and finality. |
| Access | A remote RPC response can report a receipt. Independent verification requires checking the relevant chain data and execution rules. |

Unlike the Bitcoin example above, the execution fee depends on a block base fee and charged gas. The comparison uses a specification example on one side and hypothetical inputs on the other. It supplies no empirical comparison of cost, throughput or security. No Ethereum transaction was signed or submitted, and no node or receipt was queried.

### Assessment record

- Claim: ART-0062-C02, the type-2 fee calculation and cap condition above.
- Assessment: derived from the EIP-1559 fee rules under the stated inputs.
- Rationale: the priority fee is capped by the difference between the maximum fee and the base fee. Multiplying each component by charged gas gives the example totals.
- Assumption: the transaction otherwise meets applicable rules and the stated gas is charged.
- Limitation or objection: this calculation does not validate a signature, execute code, establish inclusion or include other fee types.
- Review: Noetica AI-assisted specification review and arithmetic regression, 2027-01-02. Independent technical review pending.
