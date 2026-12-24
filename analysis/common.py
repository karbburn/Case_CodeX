"""Shared loaders and P&L logic for the Second Shift case analysis.

All monetary values are in INR. The pilot rules follow the case brief:
- Reading Room: Rs 10 off each partner unit.
- Office Court: Rs 12 handling per partner unit.
- River Steps: buyer pays Rs 45 extra per partner unit for Cold_coffee and
  Brownie_set only; each premium portion prepared costs Rs 17 even if unsold.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "CODEX2026"
OUT_DIR = ROOT / "analysis" / "outputs"
INPUT_DIR = ROOT / "analysis" / "inputs"

OPS_COST = 50_400
PREMIUM_PREP_COST = 17
PREMIUM_OFFERS = ("Cold_coffee", "Brownie_set")
READING_ROOM_DISCOUNT = 10
OFFICE_COURT_HANDLING = 12
RIVER_STEPS_PREMIUM = 45

SITE_ORDER = ("Reading Room", "Office Court", "River Steps")
PILOT_FEES = {
    "Reading Room": {"venue": 60_000, "partner_fee": 16_000},
    "Office Court": {"venue": 65_000, "partner_fee": 20_000},
    "River Steps": {"venue": 74_000, "partner_fee": 12_000},
}


def load_inputs() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load and sanity-check Pilot.csv and Menu.csv."""
    pilot = pd.read_csv(DATA_DIR / "Pilot.csv")
    menu = pd.read_csv(DATA_DIR / "Menu.csv")

    assert len(pilot) == 108, f"Expected 108 site-evenings, got {len(pilot)}"
    assert len(menu) == 864, f"Expected 864 menu rows, got {len(menu)}"
    required_pilot = {
        "Site", "Week", "Day", "Event", "Passers", "Direct_bills",
        "Direct_repeat_bills", "Partner_bills", "Partner_repeat_bills",
        "Partner_A_units", "Premium_prepared", "Avg_wait_min", "Marketing_INR",
    }
    required_menu = {
        "Site", "Week", "Day", "Offer", "Price_INR", "Cost_INR",
        "Direct_units", "Partner_units",
    }
    assert required_pilot.issubset(pilot.columns)
    assert required_menu.issubset(menu.columns)
    assert set(pilot["Site"]) == set(SITE_ORDER)
    assert set(menu["Site"]) == set(SITE_ORDER)
    assert set(menu["Offer"]) == {
        "Chai", "Filter_coffee", "Lime_soda", "Cold_coffee",
        "Bun_maska_set", "Poha_set", "Sandwich_set", "Brownie_set",
    }

    # One price/cost per offer across every site-evening.
    price_cost = menu.groupby("Offer")[["Price_INR", "Cost_INR"]].nunique()
    assert (price_cost == 1).all().all(), "Price/cost varies within an offer"

    # Every site-week-day in Menu must exist in Pilot and vice versa.
    menu_keys = set(map(tuple, menu[["Site", "Week", "Day"]].drop_duplicates().to_numpy()))
    pilot_keys = set(map(tuple, pilot[["Site", "Week", "Day"]].to_numpy()))
    assert menu_keys == pilot_keys
    return pilot, menu


def enrich_menu(menu: pd.DataFrame, pilot: pd.DataFrame) -> pd.DataFrame:
    """Add channel revenue, cost and contribution columns to menu rows."""
    m = menu.merge(
        pilot[["Site", "Week", "Day", "Premium_prepared"]],
        on=["Site", "Week", "Day"],
        how="left",
        validate="many_to_one",
    )
    assert len(m) == len(menu)

    m["Units"] = m["Direct_units"] + m["Partner_units"]
    m["Direct_revenue"] = m["Price_INR"] * m["Direct_units"]
    m["Direct_product_cost"] = m["Cost_INR"] * m["Direct_units"]
    m["Direct_contribution"] = m["Direct_revenue"] - m["Direct_product_cost"]

    partner_price = m["Price_INR"].astype(float)
    partner_handling_per_unit = np.zeros(len(m))
    is_reading = m["Site"].eq("Reading Room")
    is_office = m["Site"].eq("Office Court")
    is_river = m["Site"].eq("River Steps")
    is_premium = m["Offer"].isin(PREMIUM_OFFERS)

    partner_price = partner_price.where(~is_reading, partner_price - READING_ROOM_DISCOUNT)
    partner_price = partner_price.where(
        ~(is_river & is_premium), partner_price + RIVER_STEPS_PREMIUM
    )
    partner_handling_per_unit = np.where(is_office, OFFICE_COURT_HANDLING, 0)

    m["Partner_unit_price"] = partner_price
    m["Partner_revenue"] = m["Partner_unit_price"] * m["Partner_units"]
    m["Partner_product_cost"] = m["Cost_INR"] * m["Partner_units"]
    m["Partner_handling"] = partner_handling_per_unit * m["Partner_units"]
    # Before the Rs 17 premium-preparation cost at River Steps (applied per evening).
    m["Partner_contribution_gross"] = (
        m["Partner_revenue"] - m["Partner_product_cost"] - m["Partner_handling"]
    )
    m["Revenue"] = m["Direct_revenue"] + m["Partner_revenue"]
    m["Product_cost"] = m["Direct_product_cost"] + m["Partner_product_cost"]
    return m


def build_evening_pnl(menu_enriched: pd.DataFrame, pilot: pd.DataFrame) -> pd.DataFrame:
    """Aggregate menu rows to site-week-day evenings and attach pilot records."""
    agg = (
        menu_enriched.groupby(["Site", "Week", "Day"], as_index=False)
        .agg(
            Direct_units=("Direct_units", "sum"),
            Partner_units=("Partner_units", "sum"),
            Units=("Units", "sum"),
            Direct_revenue=("Direct_revenue", "sum"),
            Direct_product_cost=("Direct_product_cost", "sum"),
            Direct_contribution=("Direct_contribution", "sum"),
            Partner_revenue=("Partner_revenue", "sum"),
            Partner_product_cost=("Partner_product_cost", "sum"),
            Partner_handling=("Partner_handling", "sum"),
            Partner_contribution_gross=("Partner_contribution_gross", "sum"),
        )
    )
    ev = agg.merge(
        pilot,
        on=["Site", "Week", "Day"],
        how="left",
        validate="one_to_one",
    )
    assert len(ev) == 108

    ev["Event"] = ev["Event"].fillna("None")
    ev["Partner_A_units"] = ev["Partner_A_units"].fillna(0).astype(int)
    ev["Premium_prepared"] = ev["Premium_prepared"].fillna(0).astype(int)
    ev["Premium_cost"] = np.where(
        ev["Site"].eq("River Steps"), PREMIUM_PREP_COST * ev["Premium_prepared"], 0
    )
    ev["Partner_net_contribution"] = ev["Partner_contribution_gross"] - ev["Premium_cost"]
    ev["Contribution"] = ev["Direct_contribution"] + ev["Partner_net_contribution"]
    return ev


def pilot_summary(
    menu_enriched: pd.DataFrame,
    pilot: pd.DataFrame,
    evening_pnl: pd.DataFrame,
) -> pd.DataFrame:
    """Return the 12-week pilot P&L and diagnostics for each site."""
    rows = []
    for site in SITE_ORDER:
        ms = menu_enriched[menu_enriched["Site"].eq(site)]
        ps = pilot[pilot["Site"].eq(site)]
        es = evening_pnl[evening_pnl["Site"].eq(site)]
        fees = PILOT_FEES[site]
        fixed = fees["venue"] + fees["partner_fee"] + OPS_COST + ps["Marketing_INR"].sum()
        direct_contrib = ms["Direct_contribution"].sum()
        partner_gross = ms["Partner_contribution_gross"].sum()
        premium_cost = es["Premium_cost"].sum()
        partner_net = partner_gross - premium_cost
        total_contrib = direct_contrib + partner_net
        surplus = total_contrib - fixed
        rows.append(
            {
                "Site": site,
                "Evenings": len(es),
                "Direct_units": int(ms["Direct_units"].sum()),
                "Partner_units": int(ms["Partner_units"].sum()),
                "Total_units": int(ms["Units"].sum()),
                "Direct_revenue": direct_contrib + ms["Direct_product_cost"].sum(),
                "Direct_product_cost": ms["Direct_product_cost"].sum(),
                "Direct_contribution": direct_contrib,
                "Partner_revenue": ms["Partner_revenue"].sum(),
                "Partner_product_cost": ms["Partner_product_cost"].sum(),
                "Partner_handling": ms["Partner_handling"].sum(),
                "Partner_contribution_gross": partner_gross,
                "Premium_prepared": int(es["Premium_prepared"].sum()),
                "Premium_cost": premium_cost,
                "Partner_net_contribution": partner_net,
                "Total_contribution": total_contrib,
                "Direct_share": direct_contrib / total_contrib,
                "Partner_net_share": partner_net / total_contrib,
                "Venue": fees["venue"],
                "Partner_fee": fees["partner_fee"],
                "Ops": OPS_COST,
                "Marketing": ps["Marketing_INR"].sum(),
                "Fixed_total": fixed,
                "Surplus": surplus,
                "Passers": ps["Passers"].sum(),
                "Direct_bills": ps["Direct_bills"].sum(),
                "Partner_bills": ps["Partner_bills"].sum(),
                "Direct_repeat_bills": ps["Direct_repeat_bills"].sum(),
                "Partner_repeat_bills": ps["Partner_repeat_bills"].sum(),
                "Partner_A_units": int(es["Partner_A_units"].sum()),
                "Avg_wait_min": ps["Avg_wait_min"].mean(),
            }
        )
    summary = pd.DataFrame(rows).set_index("Site").loc[list(SITE_ORDER)]
    # Tie out site summary to the evening ledger.
    for site in SITE_ORDER:
        assert np.isclose(
            summary.loc[site, "Total_contribution"],
            evening_pnl.loc[evening_pnl["Site"].eq(site), "Contribution"].sum(),
        )
    return summary
