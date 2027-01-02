# The Worldwide Computer Chip Industry: A Non-Technical Field Guide

## 1. Scope

A semiconductor supply chain connects design decisions, fabrication, packaging and finished systems. This guide explains the major stages and the questions an analyst can ask. The inherited source is preserved separately. Company positions and policy rules vary over time.

## 2. Devices and workloads

A chip implements functions with circuits. CPUs handle varied control-oriented workloads. GPUs can execute many similar operations in parallel. Specialized accelerators target particular operations, often trading flexibility for efficiency. A system on chip integrates multiple functions. Actual performance depends on software, memory and power as well as arithmetic capacity.

## 3. Design

Design begins with requirements for functionality, power, area and cost. Engineers describe and verify the design before preparing manufacturing data. Electronic design automation tools support these tasks, while reusable intellectual property can reduce repeated work. Verification cannot guarantee the absence of defects.

## 4. Fabrication

A fab processes wafers through repeated deposition, patterning, etching and other steps. Lithography transfers patterns using light and masks. ASML describes EUV and DUV as distinct lithography technologies. Process-node names should not be read as a single physical dimension across manufacturers. Yield is the fraction of usable output under a stated definition.

## 5. Packaging and test

Packaging connects and protects dies and provides paths for power, signals and heat. Multi-die packages can combine components made on different processes. Memory integration and thermal constraints affect system design. A bottleneck depends on the specific package, supply contracts and available capacity.

## 6. Business models

Fabless firms design chips and contract fabrication. Foundries manufacture for customers. Integrated device manufacturers combine design and manufacturing to varying degrees. Packaging and testing may be performed by specialists. TSMC describes its business as a dedicated foundry and offers advanced packaging services.

## 7. Markets

Phones, data centers, vehicles and industrial systems have different requirements for cost, power, reliability and qualification. A price comparison needs a product definition, contract period and volume. Revenue share and unit share measure different things.

## 8. Cycles

Demand shocks can prompt customers to increase orders while capacity takes time to expand. Later inventory correction can reduce orders. The duration and severity vary by segment. A fixed cycle length is a hypothesis to test, not a forecasting rule.

## 9. Historical perspective

The growth of contract manufacturing enabled firms to specialize in design. Mobile devices and cloud computing subsequently changed demand for integrated and accelerated computing. These developments overlap in time and differ across markets. A fuller history requires dated company and technical records.

## 10. Industry assessment

Separate design capacity, wafer capacity, packaging capacity and system demand. Track comparable measures over time, including inventory, utilization and capital expenditure. Company disclosures provide a starting point, with differences in reporting periods and definitions recorded.

## 11. AI systems

Training and inference place different demands on compute, memory and networking. High-bandwidth memory and advanced packaging can constrain particular configurations. System throughput also depends on software, power and cooling. Scenarios should specify workloads and assumptions.

## 12. Policy and geography

Export restrictions, subsidies and investment policies can change access to equipment and markets. Their scope depends on jurisdiction, date and product classification. Verify the applicable official text before relying on a policy description. Geographic concentration creates exposure to disruptions at several distinct stages.

## 13. Monitoring

For each quarter, record the source date, product segment and measurement unit. Compare company disclosures with independent industry estimates. Separate observed capacity from announced projects and forecasts. Revisit assumptions when evidence changes.

## References and limits

- [TSMC company profile](https://www.tsmc.com/english/aboutTSMC/company_profile), company description of its foundry model and services.
- [ASML 2025 strategic report](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf-1#page=16), lithography portfolio.
- The legacy bibliography remains in [the original text](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/chip-industry/main.md). Its citations and numerical claims require further review.

## Bounded industry-source review — 2027-01-01

AI-assisted review of company disclosures. Company descriptions establish what the firms report about their businesses. They do not supply independent market shares or capacity forecasts.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0084-C01 | supported | [TSMC’s 2025 annual report](https://investor.tsmc.com/sites/ir/annual-report/2025/2025%20Annual%20Report.E.pdf) describes foundry manufacturing and advanced packaging services, including CoWoS. | Company reporting | The report describes TSMC’s own offerings. | A packaging service is distinct from wafer fabrication capacity. | No independent capacity or utilization estimate was checked. |
| ART-0084-C02 | supported | [ASML’s 2025 strategic report](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf-1) describes its lithography portfolio. | Company reporting | The reporting period is 2025. | A technology portfolio does not establish the share of every process step. | No current sales or export eligibility was verified. |
