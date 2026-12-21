# AI Governance & 11-Point Quality-Control Checklist

This checklist mirrors Section 10 of the *Corporate Strategy AI Prompt Reference Guide*, ensuring the entire case study is auditable, transparent, and honest about what is verified fact versus illustrative simulation.

## 1. Pre-Presentation Quality-Control Audit

| # | Check | Status | Notes |
| :-: | :--- | :---: | :--- |
| **1** | Is the decision to be made explicit? | Pass | Clearly defined in `01-problem-framing/decision-statement.md` (90-day Board decision on a 12-month tokenised MMF pilot). |
| **2** | Does the analysis answer the question asked—or has scope drifted? | Pass | Every vertical directly informs whether to launch, via which operating model, and under what decision gates. |
| **3** | Can every important factual claim be traced to a reliable source and date? | Pass | Anchored to FCA PS26/7 (30 April 2026), Basel SCO 60 (effective 1 January 2026), and ECB Macroprudential Bulletin (April 2026). |
| **4** | Are assumptions and estimates labelled, with validation plans? | Pass | All AUM, fee bps, opex, and implementation cost inputs are explicitly labelled illustrative placeholders pending Day-60 validation. |
| **5** | Can the calculations be reproduced and checked? | Pass | `03-financial-model/tokenised_mmf_business_case.py` executes cleanly with zero external dependencies. |
| **6** | Have alternative explanations and downside scenarios been considered? | Pass | Includes Status Quo/Monitor, Downside scenario (high cannibalisation), and explicit criteria that would reverse the recommendation. |
| **7** | Do the insights logically support the recommendation? | Pass | Mapped explicitly via the Finding → Insight → Implication → Action table in `05-synthesis-and-options/options-assessment.md`. |
| **8** | Are the options genuinely distinct and compared consistently? | Pass | 4 distinct operating models scored against the same 5 weighted criteria. |
| **9** | Are implementation capacity, dependencies, cost and risk addressed? | Pass | 4-phase roadmap, Year-1 budget cap (£750k–£1.25m), depositary oversight, and risk/mitigation register included. |
| **10** | Does the executive summary state the answer, value and decision required? | Pass | Both `README.md` and Slide 1 of `06-executive-deck/board-decision-deck.md` lead with the recommendation and Day-60 Board asks. |
| **11** | Can the author explain the work without relying on AI output? | Pass | Grounded directly in my November 2026 white paper, *The Digital Finance Transformation*, and live institutional strategy experience. |

## 2. How to Represent This Honestly in Interviews
> *"This is a self-directed corporate strategy simulation applying end-to-end strategy fundamentals to the institutional tokenised-fund framework in my November 2026 white paper. Public regulatory facts are verified against 2026 primary sources; fund-specific financials are illustrative placeholders built into a reproducible Python scenario engine."*
