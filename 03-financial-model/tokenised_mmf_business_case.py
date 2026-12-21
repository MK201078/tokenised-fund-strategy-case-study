"""
Tokenised MMF Share Class — 3-Year Driver-Based Business Case (Illustrative Simulation)
Vertical 3: Financial Modelling & Business Cases

Author: Michael King
Disclosure: All financial inputs are illustrative placeholders for a simulated
£5bn UK-authorised institutional asset manager assessing a partner-led
tokenised MMF share class under UK FCA Policy Statement PS26/7.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class ScenarioInputs:
    name: str
    # Target Tokenised Share Class AUM (£m) by year
    aum_year_1: float
    aum_year_2: float
    aum_year_3: float
    # % of AUM that is net-new (remainder cannibalised from existing MMF share classes)
    net_new_pct: float
    # Pricing & vendor variable fee (basis points; 1 bp = 0.01% = 0.0001)
    gross_fee_bps: float
    vendor_dlt_fee_bps: float
    # One-off Year-1 implementation costs (£m): legal, depositary, tech integration, audit
    one_off_impl_cost: float
    # Recurring annual incremental operating costs (£m): compliance, ops, platform licence
    annual_opex: float
    # Illustrative annual operational reconciliation / settlement savings (£m)
    annual_ops_savings: float


def run_model(s: ScenarioInputs, discount_rate: float = 0.10) -> Dict:
    """Calculate 3-year incremental cash flows, cumulative payback, and NPV."""
    aums: List[float] = [s.aum_year_1, s.aum_year_2, s.aum_year_3]
    yearly_results = []
    cum_cf = 0.0
    npv = 0.0

    for yr, total_aum in enumerate(aums, start=1):
        net_new_aum = total_aum * s.net_new_pct
        # Revenue earned only on net-new AUM (avoiding double-counting cannibalised AUM)
        gross_rev = net_new_aum * (s.gross_fee_bps / 10_000.0)
        vendor_var_cost = total_aum * (s.vendor_dlt_fee_bps / 10_000.0)
        impl_cost = s.one_off_impl_cost if yr == 1 else 0.0

        ebitda = gross_rev - vendor_var_cost - s.annual_opex + s.annual_ops_savings - impl_cost
        cum_cf += ebitda
        npv += ebitda / ((1.0 + discount_rate) ** yr)

        yearly_results.append({
            "year": yr,
            "total_aum_m": round(total_aum, 1),
            "net_new_aum_m": round(net_new_aum, 1),
            "gross_rev_m": round(gross_rev, 3),
            "vendor_cost_m": round(vendor_var_cost, 3),
            "ebitda_cf_m": round(ebitda, 3),
            "cum_cf_m": round(cum_cf, 3),
        })

    return {
        "scenario": s.name,
        "years": yearly_results,
        "total_3y_cf_m": round(cum_cf, 3),
        "npv_10pct_m": round(npv, 3),
    }


def main() -> None:
    scenarios = [
        ScenarioInputs(
            name="Downside",
            aum_year_1=75.0, aum_year_2=150.0, aum_year_3=250.0,
            net_new_pct=0.35, gross_fee_bps=15.0, vendor_dlt_fee_bps=4.0,
            one_off_impl_cost=1.20, annual_opex=0.35, annual_ops_savings=0.05,
        ),
        ScenarioInputs(
            name="Base",
            aum_year_1=150.0, aum_year_2=350.0, aum_year_3=650.0,
            net_new_pct=0.55, gross_fee_bps=18.0, vendor_dlt_fee_bps=3.0,
            one_off_impl_cost=0.95, annual_opex=0.30, annual_ops_savings=0.12,
        ),
        ScenarioInputs(
            name="Upside",
            aum_year_1=250.0, aum_year_2=600.0, aum_year_3=1_100.0,
            net_new_pct=0.70, gross_fee_bps=20.0, vendor_dlt_fee_bps=2.5,
            one_off_impl_cost=0.90, annual_opex=0.30, annual_ops_savings=0.20,
        ),
    ]

    print("=== Tokenised MMF Business Case (Illustrative £m) ===\n")
    for s in scenarios:
        res = run_model(s)
        print(f"Scenario: {res['scenario']} | 3-Year Cum. CF: £{res['total_3y_cf_m']}m | NPV (10%): £{res['npv_10pct_m']}m")
        for row in res["years"]:
            print(
                f"  Y{row['year']}: Total AUM £{row['total_aum_m']}m "
                f"(Net-New £{row['net_new_aum_m']}m) | "
                f"Rev £{row['gross_rev_m']}m | Vendor £{row['vendor_cost_m']}m | "
                f"EBITDA/CF £{row['ebitda_cf_m']}m | Cum £{row['cum_cf_m']}m"
            )
        print()


if __name__ == "__main__":
    main()
