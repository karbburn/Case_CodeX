"""Step 4 - Launch economics at the Atal Bridge landing, Ahmedabad.

Uses the River Steps pilot and the dry-season finding to compare:
- Partner plan: new partner (SAAG), partner fee and premium terms retained.
- Own plan: no partner fee, no partner terms, no customer list, partial
  replacement of former partner units through direct sales.

Writes:
- analysis/outputs/launch_comparison.csv
- analysis/outputs/launch_scenarios.csv
- analysis/outputs/launch_thresholds.csv
- analysis/outputs/launch_inputs.csv
"""
from __future__ import annotations

import math

import pandas as pd

from common import (
    OPS_COST,
    OUT_DIR,
    PREMIUM_PREP_COST,
    build_evening_pnl,
    enrich_menu,
    load_inputs,
)

SITE = "River Steps"
VENUE_FEE = 74_000
PARTNER_FEE = 12_000
PARTNER_MARKETING = 12_000
OWN_MARKETING = 24_000
FIXED_CAP = 150_000
OWN_REPLACEMENT_CENTRAL = 0.50

# Columns normalised when an event evening is replaced by the same-day,
# non-event average.
PNL_COLS = (
    "Direct_units",
    "Partner_units",
    "Units",
    "Direct_contribution",
    "Partner_net_contribution",
    "Contribution",
    "Premium_cost",
    "Marketing_INR",
    "Premium_prepared",
)


def _normalise(e: pd.DataFrame, keep: pd.Series) -> dict[str, float]:
    """Normalise evenings where `keep` is False to same-day non-event means.

    Non-event rows are the baseline. Each dropped evening is replaced by the
    mean of the non-event rows on the same weekday.
    """
    non_event = e[~e["_event"]]
    out: dict[str, float] = {}
    dropped = e[~keep]
    for col in PNL_COLS:
        replacement = 0.0
        for _, row in dropped.iterrows():
            replacement += non_event.loc[non_event["Day"].eq(row["Day"]), col].mean()
        out[col] = float(e.loc[keep, col].sum() + replacement)
    return out


def main() -> None:
    pilot, menu = load_inputs()
    menu_enriched = enrich_menu(menu, pilot)
    ev = build_evening_pnl(menu_enriched, pilot)
    e = ev[ev["Site"].eq(SITE)].copy().reset_index(drop=True)
    e["_event"] = e["Event"].ne("None")
    e["_rain"] = e["Event"].eq("Rain")
    e["_music"] = e["Event"].eq("Music")

    # --- Pilot and dry-season normalisations -------------------------------
    pilot_surplus = (
        e["Contribution"].sum()
        - (VENUE_FEE + PARTNER_FEE + OPS_COST + e["Marketing_INR"].sum())
    )
    rain_base = _normalise(e, ~e["_rain"])
    dry_base = _normalise(e, ~e["_event"])
    music_base = _normalise(e, ~e["_music"])

    rain_delta = rain_base["Contribution"] - e["Contribution"].sum()
    music_delta = music_base["Contribution"] - e["Contribution"].sum()
    all_event_delta = dry_base["Contribution"] - e["Contribution"].sum()
    pilot_dry_surplus = (
        rain_base["Contribution"]
        - (VENUE_FEE + PARTNER_FEE + OPS_COST + e["Marketing_INR"].sum())
    )
    pilot_all_event_surplus = (
        dry_base["Contribution"]
        - (VENUE_FEE + PARTNER_FEE + OPS_COST + e["Marketing_INR"].sum())
    )

    assert abs(rain_delta - 11_230.142857142857) < 0.01
    assert abs(music_delta - (-3_932.571428571429)) < 0.01
    assert abs(pilot_surplus - 22_693.0) < 0.01
    assert abs(pilot_dry_surplus - 33_923.14285714284) < 0.01
    assert abs(pilot_all_event_surplus - 29_990.57142857142) < 0.01

    # Former partner mix and the direct margin earned if those units are
    # replaced through direct sales at menu prices.
    rs_menu = menu_enriched[menu_enriched["Site"].eq(SITE)]
    former_partner = (
        rs_menu[rs_menu["Partner_units"].gt(0)]
        .groupby("Offer")
        .agg(Partner_units=("Partner_units", "sum"), Price=("Price_INR", "first"), Cost=("Cost_INR", "first"))
    )
    former_partner["Direct_margin"] = former_partner["Price"] - former_partner["Cost"]
    replacement_margin = float(
        (former_partner["Partner_units"] * former_partner["Direct_margin"]).sum()
        / former_partner["Partner_units"].sum()
    )
    assert abs(replacement_margin - 100.64935064935065) < 1e-9

    # --- Launch fixed costs ------------------------------------------------
    partner_fixed = VENUE_FEE + PARTNER_FEE + OPS_COST + PARTNER_MARKETING
    own_fixed = VENUE_FEE + OPS_COST + OWN_MARKETING
    assert partner_fixed == own_fixed == 148_400
    assert partner_fixed <= FIXED_CAP and own_fixed <= FIXED_CAP
    # Check the brief's marketing headroom at the same venue/ops base.
    assert PARTNER_MARKETING <= FIXED_CAP - (VENUE_FEE + PARTNER_FEE + OPS_COST)
    assert OWN_MARKETING <= FIXED_CAP - (VENUE_FEE + OPS_COST)

    # --- Partner plan ------------------------------------------------------
    partner_units = rain_base["Partner_units"]
    partner_net_per_unit = rain_base["Partner_net_contribution"] / partner_units
    direct_base = rain_base["Direct_contribution"]
    partner_contrib = rain_base["Partner_net_contribution"]
    partner_surplus = rain_base["Contribution"] - partner_fixed
    partner_surplus_no_music = dry_base["Contribution"] - partner_fixed
    partner_no_music_net_per_unit = dry_base["Partner_net_contribution"] / dry_base["Partner_units"]

    partner_be_units = (partner_fixed - direct_base) / partner_net_per_unit
    partner_be_weekly = partner_be_units / 12
    partner_base_weekly = partner_units / 12

    # --- Own plan ----------------------------------------------------------
    # Central assumption: 50% of dry-season former partner units are replaced
    # via direct sales; no partner fee, terms, or premium preparation.
    replacement_full = partner_units
    own0_surplus = direct_base - own_fixed
    own_rows = []
    for share in (0.0, 0.25, 0.50, 0.75, 1.0):
        units = share * replacement_full
        surplus = own0_surplus + units * replacement_margin
        own_rows.append(
            {
                "Replacement_share": share,
                "Replacement_units": units,
                "Own_surplus": surplus,
                "Gap_vs_partner_base": partner_surplus - surplus,
            }
        )
    own_tbl = pd.DataFrame(own_rows)
    own50 = own_tbl.loc[own_tbl["Replacement_share"].eq(OWN_REPLACEMENT_CENTRAL), "Own_surplus"].iloc[0]
    own100 = own_tbl.loc[own_tbl["Replacement_share"].eq(1.0), "Own_surplus"].iloc[0]
    own_be_units = (own_fixed - direct_base) / replacement_margin
    own_be_share = own_be_units / replacement_full

    # Sensitivity: strip the two Music Saturdays as well as normalising rain.
    own50_no_music = (
        dry_base["Direct_contribution"]
        + OWN_REPLACEMENT_CENTRAL * dry_base["Partner_units"] * replacement_margin
        - own_fixed
    )
    own100_no_music = (
        dry_base["Direct_contribution"] + dry_base["Partner_units"] * replacement_margin - own_fixed
    )
    own_be_units_no_music = (own_fixed - dry_base["Direct_contribution"]) / replacement_margin

    # --- Switch rule: partner surplus vs 50%-replacement own fallback ------
    # Both plans share the same direct base and fixed total, so parity depends
    # only on partner units versus half the former partner units.
    parity_units = (
        OWN_REPLACEMENT_CENTRAL * replacement_full * replacement_margin / partner_net_per_unit
    )
    parity_weekly = parity_units / 12
    parity_week4 = parity_units / 3
    switch_threshold_week4 = math.floor(parity_week4)
    partner_surplus_at_parity = direct_base + parity_units * partner_net_per_unit - partner_fixed
    assert abs(partner_surplus_at_parity - own50) < 1e-6

    # Partner base units needed to keep the plan profitable (not just better
    # than own). This is reported alongside the switch rule for context.
    break_even_week4 = math.ceil(partner_be_units / 3)

    # --- Output tables -----------------------------------------------------
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    comparison = pd.DataFrame(
        {
            "Plan": ["Partner base (dry-season run-rate)", "Partner downside (no Music uplift)", "Own - 0% replaced", "Own - 25% replaced", "Own - 50% replaced (central)", "Own - 75% replaced", "Own - 100% replaced"],
            "Partner_fee": [PARTNER_FEE, PARTNER_FEE, 0, 0, 0, 0, 0],
            "Marketing": [PARTNER_MARKETING, PARTNER_MARKETING, OWN_MARKETING, OWN_MARKETING, OWN_MARKETING, OWN_MARKETING, OWN_MARKETING],
            "Fixed_total": [partner_fixed, partner_fixed, own_fixed, own_fixed, own_fixed, own_fixed, own_fixed],
            "Contribution": [
                rain_base["Contribution"],
                dry_base["Contribution"],
                direct_base,
                direct_base + 0.25 * replacement_full * replacement_margin,
                direct_base + 0.50 * replacement_full * replacement_margin,
                direct_base + 0.75 * replacement_full * replacement_margin,
                direct_base + replacement_full * replacement_margin,
            ],
            "Surplus": [
                partner_surplus,
                partner_surplus_no_music,
                own0_surplus,
                own_tbl.loc[1, "Own_surplus"],
                own50,
                own_tbl.loc[3, "Own_surplus"],
                own100,
            ],
        }
    )
    comparison.to_csv(OUT_DIR / "launch_comparison.csv", index=False)

    scenarios = pd.DataFrame(
        [
            {"Scenario": "Partner base", "Units_basis": "Rain-normalised pilot run-rate (36 evenings)", "Partner_units": partner_units, "Partner_net_per_unit": partner_net_per_unit, "Direct_base": direct_base, "Own_replacement_units": "", "Contribution": rain_base["Contribution"], "Fixed": partner_fixed, "Surplus": partner_surplus},
            {"Scenario": "Partner downside - no Music uplift", "Units_basis": "All-event-normalised pilot run-rate", "Partner_units": dry_base["Partner_units"], "Partner_net_per_unit": partner_no_music_net_per_unit, "Direct_base": dry_base["Direct_contribution"], "Own_replacement_units": "", "Contribution": dry_base["Contribution"], "Fixed": partner_fixed, "Surplus": partner_surplus_no_music},
            {"Scenario": "Own - 50% replacement", "Units_basis": "Direct base + replacement of half of former partner units", "Partner_units": 0.0, "Partner_net_per_unit": "", "Direct_base": direct_base, "Own_replacement_units": 0.50 * replacement_full, "Contribution": direct_base + 0.50 * replacement_full * replacement_margin, "Fixed": own_fixed, "Surplus": own50},
            {"Scenario": "Own - 100% replacement", "Units_basis": "Direct base + replacement of all former partner units", "Partner_units": 0.0, "Partner_net_per_unit": "", "Direct_base": direct_base, "Own_replacement_units": replacement_full, "Contribution": direct_base + replacement_full * replacement_margin, "Fixed": own_fixed, "Surplus": own100},
            {"Scenario": "Own downside - 50% replacement, no Music uplift", "Units_basis": "All-event-normalised direct base + half replacement", "Partner_units": 0.0, "Partner_net_per_unit": "", "Direct_base": dry_base["Direct_contribution"], "Own_replacement_units": 0.50 * dry_base["Partner_units"], "Contribution": dry_base["Direct_contribution"] + 0.50 * dry_base["Partner_units"] * replacement_margin, "Fixed": own_fixed, "Surplus": own50_no_music},
            {"Scenario": "Own downside - 100% replacement, no Music uplift", "Units_basis": "All-event-normalised direct base + full replacement", "Partner_units": 0.0, "Partner_net_per_unit": "", "Direct_base": dry_base["Direct_contribution"], "Own_replacement_units": dry_base["Partner_units"], "Contribution": dry_base["Direct_contribution"] + dry_base["Partner_units"] * replacement_margin, "Fixed": own_fixed, "Surplus": own100_no_music},
        ]
    )
    scenarios.to_csv(OUT_DIR / "launch_scenarios.csv", index=False)

    thresholds = pd.DataFrame(
        [
            {"Metric": "Partner break-even units (surplus = 0)", "Value": partner_be_units, "Unit": "partner units / 12 weeks"},
            {"Metric": "Partner break-even weekly pace", "Value": partner_be_weekly, "Unit": "partner units / week"},
            {"Metric": "Partner break-even Week-4 cumulative", "Value": break_even_week4, "Unit": "partner units by end Week 4"},
            {"Metric": "Partner base units", "Value": partner_units, "Unit": "partner units / 12 weeks"},
            {"Metric": "Partner base weekly pace", "Value": partner_base_weekly, "Unit": "partner units / week"},
            {"Metric": "Partner parity vs own 50% fallback - units", "Value": parity_units, "Unit": "partner units / 12 weeks"},
            {"Metric": "Partner parity vs own 50% fallback - weekly pace", "Value": parity_weekly, "Unit": "partner units / week"},
            {"Metric": "Partner parity vs own 50% fallback - Week-4 cumulative (exact)", "Value": parity_week4, "Unit": "partner units by end Week 4"},
            {"Metric": "SWITCH THRESHOLD - Week-4 cumulative", "Value": switch_threshold_week4, "Unit": "partner units or fewer by end Week 4"},
            {"Metric": "Partner plan surplus at switch threshold", "Value": partner_surplus_at_parity, "Unit": "INR"},
            {"Metric": "Own plan break-even replacement units", "Value": own_be_units, "Unit": "replacement units / 12 weeks"},
            {"Metric": "Own plan break-even replacement share", "Value": own_be_share, "Unit": "share of former partner units"},
            {"Metric": "Own break-even replacement units - no Music downside", "Value": own_be_units_no_music, "Unit": "replacement units / 12 weeks"},
            {"Metric": "Rain-normalisation delta", "Value": rain_delta, "Unit": "INR contribution / 12 weeks"},
            {"Metric": "Music-removal delta", "Value": music_delta, "Unit": "INR contribution / 12 weeks"},
            {"Metric": "All-event-normalisation delta", "Value": all_event_delta, "Unit": "INR contribution / 12 weeks"},
            {"Metric": "Pilot baseline surplus", "Value": pilot_surplus, "Unit": "INR"},
            {"Metric": "Pilot rain-normalised surplus (pilot fixed costs)", "Value": pilot_dry_surplus, "Unit": "INR"},
            {"Metric": "Pilot all-event-normalised surplus (pilot fixed costs)", "Value": pilot_all_event_surplus, "Unit": "INR"},
            {"Metric": "Launch partner surplus", "Value": partner_surplus, "Unit": "INR"},
            {"Metric": "Launch partner surplus - no Music downside", "Value": partner_surplus_no_music, "Unit": "INR"},
            {"Metric": "Launch own surplus - 50% replacement", "Value": own50, "Unit": "INR"},
            {"Metric": "Launch own surplus - 100% replacement", "Value": own100, "Unit": "INR"},
            {"Metric": "Launch own surplus - 50% replacement, no Music downside", "Value": own50_no_music, "Unit": "INR"},
            {"Metric": "Launch own surplus - 100% replacement, no Music downside", "Value": own100_no_music, "Unit": "INR"},
            {"Metric": "Partner advantage over own at 50% replacement", "Value": partner_surplus - own50, "Unit": "INR"},
        ]
    )
    thresholds.to_csv(OUT_DIR / "launch_thresholds.csv", index=False)

    inputs = pd.DataFrame(
        [
            {"Input": "Venue fee", "Value": VENUE_FEE, "Source": "Case brief"},
            {"Input": "Operations", "Value": OPS_COST, "Source": "Case brief"},
            {"Input": "Partner fee", "Value": PARTNER_FEE, "Source": "Case brief - River Steps"},
            {"Input": "Partner marketing budget", "Value": PARTNER_MARKETING, "Source": "Estimate"},
            {"Input": "Own marketing budget", "Value": OWN_MARKETING, "Source": "Estimate"},
            {"Input": "Premium preparation cost per portion", "Value": PREMIUM_PREP_COST, "Source": "Case brief - applied in pilot run-rate"},
            {"Input": "Fixed cap", "Value": FIXED_CAP, "Source": "Case brief"},
            {"Input": "Direct margin on replacement mix (INR/unit)", "Value": replacement_margin, "Source": "Pilot partner mix: 180 Cold_coffee, 359 Brownie_set at direct prices"},
            {"Input": "Partner units - rain-normalised", "Value": partner_units, "Source": "Pilot dry-season normalisation"},
            {"Input": "Direct contribution - rain-normalised", "Value": direct_base, "Source": "Pilot dry-season normalisation"},
            {"Input": "Partner net contribution - rain-normalised", "Value": partner_contrib, "Source": "Pilot dry-season normalisation"},
            {"Input": "Partner net per unit - rain-normalised", "Value": partner_net_per_unit, "Source": "Pilot dry-season normalisation"},
        ]
    )
    inputs.to_csv(OUT_DIR / "launch_inputs.csv", index=False)

    pd.set_option("display.width", 240)
    pd.set_option("display.max_columns", 40)
    print("=== Dry-season bridge (River Steps) ===")
    print(f"Pilot surplus                         {pilot_surplus:>12,.2f}")
    print(f"Rain normalisation                    {rain_delta:>+12,.2f}")
    print(f"Pilot surplus, rain-normalised        {pilot_dry_surplus:>12,.2f}")
    print(f"Music removal                         {music_delta:>+12,.2f}")
    print(f"Pilot surplus, all-event-normalised   {pilot_all_event_surplus:>12,.2f}")
    print(
        "Rain bridge: "
        f"direct {rain_base['Direct_contribution'] - e['Direct_contribution'].sum():+,.2f}; "
        f"partner {rain_base['Partner_net_contribution'] - e['Partner_net_contribution'].sum():+,.2f}"
    )
    print("\n=== Launch comparison ===")
    print(comparison.round(2).to_string(index=False))
    print("\n=== Scenarios ===")
    print(scenarios.round(2).to_string(index=False))
    print("\n=== Key thresholds ===")
    print(thresholds.round(2).to_string(index=False))

    # Sanity checks for the report's headline numbers.
    assert abs(partner_surplus - 28_883.14285714284) < 0.01
    assert abs(partner_surplus_no_music - 24_950.57142857142) < 0.01
    assert abs(own50 - (-12_459.642857142855)) < 0.01
    assert abs(own100 - 16_714.28571428571) < 0.05
    assert switch_threshold_week4 == 79
    assert abs(parity_week4 - 79.95) < 0.02
    assert abs(own_be_units - 413.65) < 0.02


if __name__ == "__main__":
    main()
