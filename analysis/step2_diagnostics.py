"""Step 2 - Pilot diagnostics: mix, order size, capacity, events and repeats.

Writes:
- analysis/outputs/evening_units.csv
- analysis/outputs/weekly_totals.csv
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import SITE_ORDER, OUT_DIR, build_evening_pnl, enrich_menu, load_inputs


def main() -> None:
    pilot, menu = load_inputs()
    menu_enriched = enrich_menu(menu, pilot)
    evening = build_evening_pnl(menu_enriched, pilot)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    evening_cols = [
        "Site", "Week", "Day", "Event", "Passers", "Direct_bills", "Partner_bills",
        "Direct_units", "Partner_units", "Units", "Premium_prepared",
        "Marketing_INR", "Direct_contribution", "Partner_net_contribution", "Contribution",
    ]
    evening[evening_cols].to_csv(OUT_DIR / "evening_units.csv", index=False)

    weekly = (
        evening.groupby(["Site", "Week"], as_index=False)
        .agg(
            Units=("Units", "sum"),
            Direct_units=("Direct_units", "sum"),
            Partner_units=("Partner_units", "sum"),
            Passers=("Passers", "sum"),
            Direct_bills=("Direct_bills", "sum"),
            Partner_bills=("Partner_bills", "sum"),
            Marketing_INR=("Marketing_INR", "sum"),
            Contribution=("Contribution", "sum"),
            Premium_prepared=("Premium_prepared", "sum"),
        )
    )
    weekly.to_csv(OUT_DIR / "weekly_totals.csv", index=False)

    pd.set_option("display.width", 240)
    pd.set_option("display.max_columns", 60)

    print("=== 1. Offer mix by site (units) ===")
    for site in SITE_ORDER:
        ms = menu_enriched[menu_enriched["Site"].eq(site)]
        mix = ms.groupby("Offer").agg(
            Direct=("Direct_units", "sum"),
            Partner=("Partner_units", "sum"),
            Units=("Units", "sum"),
            Margin_per_unit=("Price_INR", "first"),
        )
        mix["Share"] = (mix["Units"] / mix["Units"].sum()).round(3)
        mix["Margin_per_unit"] = (
            ms.groupby("Offer")[["Price_INR", "Cost_INR"]].first().eval("Price_INR - Cost_INR")
        )
        mix["Partner_share_within_offer"] = (mix["Partner"] / mix["Units"]).round(2)
        print(f"\n--- {site} ---")
        print(mix.sort_values("Units", ascending=False).to_string())

    print("\n=== 2. Order size and direct conversion ===")
    for site in SITE_ORDER:
        es = evening[evening["Site"].eq(site)]
        du, pu = es["Direct_units"].sum(), es["Partner_units"].sum()
        db, pb = es["Direct_bills"].sum(), es["Partner_bills"].sum()
        passers = es["Passers"].sum()
        print(
            f"{site:13s} direct units/bill={du / db:4.2f}  partner units/bill={pu / pb:4.2f}  "
            f"passers/evening={passers / len(es):5.1f}  direct bills/passer={db / passers:5.3f}"
        )

    print("\n=== 3. Evening units vs 110 capacity ===")
    for site in SITE_ORDER:
        es = evening[evening["Site"].eq(site)]
        print(
            f"{site:13s} mean={es['Units'].mean():5.1f}  max={es['Units'].max():3d}  "
            f"min={es['Units'].min():3d}  evenings>110={(es['Units'] > 110).sum()}  "
            f"evenings>90={(es['Units'] > 90).sum()}"
        )
    print(evening.groupby(["Site", "Day"])["Units"].agg(["mean", "min", "max"]).round(1).to_string())

    print("\n=== 4. Day-of-week averages ===")
    day = evening.groupby(["Site", "Day"]).agg(
        Units=("Units", "mean"),
        Passers=("Passers", "mean"),
        Direct_bills=("Direct_bills", "mean"),
        Partner_bills=("Partner_bills", "mean"),
        Marketing=("Marketing_INR", "mean"),
    )
    print(day.round(1).to_string())

    print("\n=== 5. River Steps premium production: prepared vs sold ===")
    rs = menu_enriched[menu_enriched["Site"].eq("River Steps")]
    rs_even = evening[evening["Site"].eq("River Steps")]
    premium_sold_partner = rs.loc[rs["Offer"].isin(["Cold_coffee", "Brownie_set"]), "Partner_units"].sum()
    premium_sold_total = rs.loc[rs["Offer"].isin(["Cold_coffee", "Brownie_set"]), "Units"].sum()
    prepared = rs_even["Premium_prepared"].sum()
    print(
        f"Premium prepared={prepared}; partner premium sold={premium_sold_partner}; "
        f"direct+partner premium sold={premium_sold_total}; leftovers={prepared - premium_sold_partner}; "
        f"waste cost={17 * (prepared - premium_sold_partner):,}"
    )
    print(
        "Premium prep per partner premium unit sold:",
        round(prepared / premium_sold_partner, 2),
    )

    print("\n=== 6. Office Court partner concentration ===")
    oc = evening[evening["Site"].eq("Office Court")]
    partner_a = oc["Partner_A_units"].sum()
    partner_units = oc["Partner_units"].sum()
    print(
        f"Partner_A units={partner_a} of partner units {partner_units} "
        f"({partner_a / partner_units:.1%}); partner bills={oc['Partner_bills'].sum()}; "
        f"avg partner units/bill={partner_units / oc['Partner_bills'].sum():.2f}"
    )
    print(oc.groupby("Week")[["Partner_A_units", "Partner_units"]].sum().to_string())

    print("\n=== 7. Repeat-bill shares ===")
    for site in SITE_ORDER:
        es = evening[evening["Site"].eq(site)]
        print(
            f"{site:13s} direct repeat {es['Direct_repeat_bills'].sum()}/{es['Direct_bills'].sum()} "
            f"= {es['Direct_repeat_bills'].sum() / es['Direct_bills'].sum():.1%}; "
            f"partner repeat {es['Partner_repeat_bills'].sum()}/{es['Partner_bills'].sum()} "
            f"= {es['Partner_repeat_bills'].sum() / es['Partner_bills'].sum():.1%}"
        )

    print("\n=== 8. Event-evening counts ===")
    print(evening.groupby(["Site", "Event"]).size().unstack(fill_value=0).to_string())

    print("\n=== 9. Weekly units and contribution ===")
    print(weekly.pivot(index="Week", columns="Site", values="Contribution").round(0).to_string())


if __name__ == "__main__":
    main()
