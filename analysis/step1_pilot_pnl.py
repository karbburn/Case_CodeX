"""Step 1 - Pilot P&L for the three cafe formats (12 weeks, 36 evenings each).

Writes:
- analysis/outputs/pilot_pnl_by_site.csv
- analysis/outputs/menu_enriched.csv
"""
from __future__ import annotations

import pandas as pd

from common import OUT_DIR, build_evening_pnl, enrich_menu, load_inputs, pilot_summary


def main() -> None:
    pilot, menu = load_inputs()
    menu_enriched = enrich_menu(menu, pilot)
    evening = build_evening_pnl(menu_enriched, pilot)
    summary = pilot_summary(menu_enriched, pilot, evening)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    summary.to_csv(OUT_DIR / "pilot_pnl_by_site.csv")
    menu_enriched.to_csv(OUT_DIR / "menu_enriched.csv", index=False)

    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 60)
    cols = [
        "Direct_units", "Partner_units", "Total_units",
        "Direct_contribution", "Partner_contribution_gross", "Premium_cost",
        "Partner_net_contribution", "Total_contribution",
        "Direct_share", "Partner_net_share", "Fixed_total", "Surplus",
    ]
    print("=== 12-week pilot P&L by site (INR) ===")
    print(summary[cols].round(0).to_string())
    print("\n=== Fixed-cost build-up (INR) ===")
    print(summary[["Venue", "Partner_fee", "Ops", "Marketing", "Fixed_total"]].to_string())
    print("\n=== Channel check: direct + partner net = total contribution ===")
    check = summary[["Direct_contribution", "Partner_net_contribution", "Total_contribution"]].copy()
    check["Recomputed"] = check["Direct_contribution"] + check["Partner_net_contribution"]
    print(check.round(0).to_string())

    # Tie out to raw menu revenue after partner terms.
    for site in summary.index:
        ms = menu_enriched[menu_enriched["Site"].eq(site)]
        raw = (ms["Revenue"] - ms["Product_cost"] - ms["Partner_handling"]).sum()
        expected = summary.loc[site, "Total_contribution"] + summary.loc[site, "Premium_cost"]
        assert abs(raw - expected) < 1e-6


if __name__ == "__main__":
    main()
