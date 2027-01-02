# The Economy of Non-Bitcoin Cryptocurrencies

## 1. Scope

Non-Bitcoin cryptoassets include tokens with different issuance, governance and settlement designs. The category is heterogeneous.

## 2. Market structure

Trading venues, custody arrangements and liquidity pools differ in access and execution. Reported volume may not measure executable liquidity.

## 3. Pricing

Prices can move with market-wide risk, token supply and liquidity. Comparisons require consistent venues, time windows and units.

### A constant-product example

Consider a hypothetical pool holding $x$ units of token A and $y$ units of token B. The reserve ratio $y/x$ is the marginal price of A in B before fees. For a single input $\Delta x$ and input fee fraction $f$, the effective input is $(1-f)\Delta x$. Under a constant-product swap, the output satisfies

$
(x+(1-f)\Delta x)(y-\Delta y)=xy,
$

so

$
\Delta y=\frac{y(1-f)\Delta x}{x+(1-f)\Delta x}.
$

This is a simplified application of the invariant described in the [Uniswap v2 core whitepaper](https://app.uniswap.org/whitepaper.pdf). It assumes ordinary token transfers, no other transactions and the maximal output consistent with the invariant. The actual input retained by the pool is $\Delta x$.

For $x=100$, $y=10\,000$, $\Delta x=10$ and $f=0.003$, the effective input is 9.97 and the output is approximately 906.61 B. The pre-fee reserve ratio is 100 B per A. Multiplying that ratio by ten gives 1,000 B, which exceeds the output of the example swap. The average execution price is about 90.66 B per A. The post-swap reserves are approximately 110 A and 9,093.39 B.

A marked valuation obtained by multiplying a quoted price by a stated supply does not establish how much the entire supply could realize on sale. Supply definitions and venue prices also matter. The [Investor.gov definition of market capitalization](https://www.investor.gov/introduction-investing/investing-basics/glossary/market-capitalization) concerns shares of a corporation. The analogy to tokens requires an explicit choice of supply and price.

## 4. Concentration

Large holdings can affect markets, but addresses do not map one-to-one to people. Distinguish custodial balances and protocol-controlled funds.

## 5. Fraud and failure

The [SEC investor alert](https://www.sec.gov/investor/alerts/ia_virtualcurrencies.pdf) warns about Ponzi schemes that may involve virtual currencies. Allegations about specific projects require primary evidence and dated findings.

## 6. Case studies

Compare mechanisms and timelines using contemporaneous records. Avoid inferring fraud from price declines alone.

## 7. Limits

The source is a historical overview, not investment advice. Current market and regulatory claims need fresh verification.

## References and limits

- https://www.sec.gov/investor/alerts/ia_virtualcurrencies.pdf
- [Legacy report](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/the-economy-of-non-bitcoin-cryptocurrencies/main.md)

Draft recovered as a descriptive market study. SEC investor alert checked for fraud context; market data and current legal status remain unverified.

## Bounded claim review — 2027-01-01

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0103-C01 | supported | The [SEC investor alert](https://www.sec.gov/investor/alerts/ia_virtualcurrencies.pdf) describes Ponzi schemes involving virtual currencies. | General fraud warning | The alert describes a risk pattern. | A price decline alone cannot identify a Ponzi scheme. | No specific token or operator was investigated. |

AI-assisted source check. Market data, legal classifications and the remaining historical claims need separate review.

## Additional bounded checks — 2027-01-02

The following example is hypothetical and does not describe a live pool.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0103-C02 | supported | The [Uniswap v2 whitepaper](https://app.uniswap.org/whitepaper.pdf) specifies a fee-adjusted reserve-product constraint. | Published v2 design | The example uses a single input and ordinary token transfers. | Other pool designs may use different invariants. | No deployed contract or current fee setting was inspected. |
| ART-0103-C03 | derived | Solving the stated invariant gives output $y(1-f)\Delta x/(x+(1-f)\Delta x)$. The example yields about 906.61 B. | Hypothetical swap | Reserves are fixed before the swap and the output is maximal. | Transfer fees or intervening trades can change the result. | No market quote or transaction was obtained. |
