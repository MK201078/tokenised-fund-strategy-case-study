# KPI Tree — Tokenised MMF Share Class (Vertical 2)

This KPI tree links the Board's top-level strategic outcome (**Risk-Adjusted Profitable Growth via Tokenised MMF**) to measurable operational, commercial, and risk sub-drivers, reflecting the success measures outlined in Section 8 of *The Digital Finance Transformation*[cite: 23, 40, 41].

```mermaid
flowchart TD
    A[Top-Level Objective:<br/>Net Incremental Profitable Growth<br/>& Operational Resilience] --> B[1. Commercial & AUM Growth]
    A --> C[2. Cost-to-Serve & Settlement Efficiency]
    A --> D[3. Risk, Custody & Control Health]

    B --> B1[Net-New Tokenised AUM<br/>excl. cannibalised share classes]
    B --> B2[Institutional Anchor<br/>Onboarding Conversion %]
    B --> B3[Average Management Fee<br/>bps]

    C --> C1[Subscription / Redemption<br/>Settlement Cycle Time]
    C --> C2[Manual Reconciliation<br/>Hours per Month]
    C --> C3[Failed / Delayed Settlement<br/>Rate %]

    D --> D1[Custody, Key & Operational<br/>Control Incidents]
    D --> D2[Counterparties Completing<br/>Due Diligence]
    D --> D3[AML / Sanctions & Register<br/>Audit Exceptions]
