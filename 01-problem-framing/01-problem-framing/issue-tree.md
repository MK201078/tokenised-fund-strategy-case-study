# MECE Issue Tree

This issue tree decomposes the top-level strategic decision into mutually exclusive, collectively exhaustive (MECE) branches to ensure analysis focuses on the 20% of questions most likely to change the Board's decision.

```mermaid
flowchart TD
    A[Should we launch a tokenised MMF share class<br/>under FCA PS26/7 in the next 12 months?] --> B[1. Market & Client Demand]
    A --> C[2. Strategic & Operational Fit]
    A --> D[3. Regulatory, Legal & Risk Readiness]
    A --> E[4. Financial & Commercial Viability]

    B --> B1[Is there verifiable institutional /<br/>family-office demand for tokenised MMF units?]
    B --> B2[Are clients motivated by yield, 24/7 settlement,<br/>or collateral mobility?]
    B --> B3[What is the competitive threat if<br/>we wait 18–24 months?]

    C --> C1[Which operating model fits best?<br/>Partner-led vs. D2F vs. Proprietary Build]
    C --> C2[Do existing transfer agents, depositaries &<br/>custodians support on-chain registers?]
    C --> C3[How do we avoid duplicating<br/>on-chain and off-chain reconciliation?]

    D --> D1[Can the AFM retain unilateral authority<br/>over the on-chain register per PS26/7?]
    D --> D2[Are AML/sanctions, MLR & smart-contract<br/>controls audit-ready?]
    D --> D3[How does Basel SCO 60 affect bank<br/>counterparties accepting units as collateral?]

    E --> E1[What is the incremental AUM × fee bps<br/>revenue build vs. cannibalisation?]
    E --> E2[What are Year-1 build, licensing,<br/>legal & depositary oversight costs?]
    E --> E3[Does the Base / Downside case meet<br/>payback & ROI thresholds?]
