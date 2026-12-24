"""Step 3 - Pilot robustness checks.

Tests:
1. Event normalisation (replace event evenings with the same-day non-event average).
2. Leave-one-week-out: replace each week with the average of the other 11 weeks.
3. Office Court loss of its largest partner account (Partner_A units).
4. River Steps rain and music sensitivities.
5. Direct-only and partner-only surplus.
6. Channel contribution table.

Writes:
- analysis/outputs/evening_pnl.csv
- analysis/outputs/channel_contribution.csv
- analysis/outputs/event_normalisation.csv
- analysis/outputs/leave_one_week_out.csv
- analysis/outputs/robustness_summary.csv
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import (
    OUT_DIR,
    OPS_COST,
    PILOT_FEES,
    SITE_ORDER,
    build_evening_pnl,
    enrich_menu,
    load_inputs,
    pilot_summary,
)


def event_normalised_surplus(
    ev: pd.DataFrame, site: str, drop_event_marketing: bool = False
) -> tuple[float, float, float]:
    """Return (baseline surplus, normalised surplus, delta)."""
    e = ev[ev["Site"].eq(site)].copy()
    fees = PILOT_FEES[site]
    base_contrib = e["Contribution"].sum()
    base_marketing = e["Marketing_INR"].sum()
    baseline_surplus = base_contrib - (fees["venue"] + fees["partner_fee"] + OPS_COST + base_marketing)

    is_event = e["Event"].ne("None")
    replacement = 0.0
    for _, row in e[is_event].iterrows():
        same_day_non_event = e[(~is_event) & (e["Day"].eq(row["Day"]))]["Contribution"]
        replacement += same_day_non_event.mean()

    normalised_contrib = e.loc[~is_event, "Contribution"].sum() + replacement
    marketing = e.loc[~is_event, "Marketing_INR"].sum() if drop_event_marketing else base_marketing
    normalised_surplus = normalised_contrib - (
        fees["venue"] + fees["partner_fee"] + OPS_COST + marketing
    )
    return baseline_surplus, normalised_surplus, normalised_surplus - baseline_surplus


def event_gap(ev: pd.DataFrame, site: str, event_name: str) -> dict[str, float]:
    """Contribution gap between an event's evenings and the same-day non-event average."""
    e = ev[ev["Site"].eq(site)]
    x = e[e["Event"].eq(event_name)]
    non = e[(e["Event"].eq("None")) & (e["Day"].isin(x["Day"].unique()))]
    replacement_mean = non.groupby("Day")["Contribution"].mean()
    replacement = sum(replacement_mean.loc[d] for d in x["Day"])
    return {
        "n": len(x),
        "actual": float(x["Contribution"].sum()),
        "mean": float(x["Contribution"].mean()) if len(x) else np.nan,
        "same_day_non_event_mean": float(non["Contribution"].mean()) if len(non) else np.nan,
        "replacement": float(replacement),
        "delta": float(replacement - x["Contribution"].sum()),
    }


def main() -> None:
    pilot, menu = load_inputs()
    menu_enriched = enrich_menu(menu, pilot)
    ev = build_evening_pnl(menu_enriched, pilot)
    summary = pilot_summary(menu_enriched, pilot, ev)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ev.to_csv(OUT_DIR / "evening_pnl.csv", index=False)

    channel = summary[
        [
            "Direct_contribution", "Partner_contribution_gross", "Premium_cost",
            "Partner_net_contribution", "Total_contribution", "Direct_share",
            "Partner_net_share", "Marketing",
        ]
    ].copy()
    channel.insert(0, "Site", channel.index)
    channel.to_csv(OUT_DIR / "channel_contribution.csv", index=False)

    # --- 1. Event normalisation ---
    event_rows = []
    for site in SITE_ORDER:
        base, norm, delta = event_normalised_surplus(ev, site, drop_event_marketing=False)
        base_b, norm_b, delta_b = event_normalised_surplus(ev, site, drop_event_marketing=True)
        n_events = int((ev["Site"].eq(site) & ev["Event"].ne("None")).sum())
        event_rows.append(
            {
                "Site": site,
                "Event_evenings": n_events,
                "Baseline_surplus": base,
                "Normalised_surplus": norm,
                "Delta": delta,
                "Normalised_surplus_drop_event_marketing": norm_b,
                "Delta_drop_event_marketing": delta_b,
            }
        )
    event_tbl = pd.DataFrame(event_rows)
    event_tbl.to_csv(OUT_DIR / "event_normalisation.csv", index=False)

    # --- 2. Leave-one-week-out ---
    loo_rows = []
    for site in SITE_ORDER:
        e = ev[ev["Site"].eq(site)]
        fees = PILOT_FEES[site]
        total_contrib = e["Contribution"].sum()
        total_marketing = e["Marketing_INR"].sum()
        for week in range(1, 13):
            w = e[e["Week"].eq(week)]
            other_contrib = (total_contrib - w["Contribution"].sum()) / 11
            other_marketing = (total_marketing - w["Marketing_INR"].sum()) / 11
            contrib_new = (total_contrib - w["Contribution"].sum()) + other_contrib
            marketing_new = (total_marketing - w["Marketing_INR"].sum()) + other_marketing
            surplus = contrib_new - (
                fees["venue"] + fees["partner_fee"] + OPS_COST + marketing_new
            )
            loo_rows.append({"Site": site, "Week": week, "Surplus": surplus})
    loo = pd.DataFrame(loo_rows)
    loo.to_csv(OUT_DIR / "leave_one_week_out.csv", index=False)
    loo_winners = loo.loc[loo.groupby("Week")["Surplus"].idxmax()].set_index("Week")["Site"]
    loo_wins = loo_winners.value_counts()

    # --- 3. Office Court Partner_A concentration ---
    oc = ev[ev["Site"].eq("Office Court")]
    partner_a_units = oc["Partner_A_units"].sum()
    partner_units = oc["Partner_units"].sum()
    oc_partner_per_unit = oc["Partner_net_contribution"].sum() / partner_units
    partner_a_loss = {}
    for share in (0.25, 0.50, 1.00):
        lost_units = partner_a_units * share
        partner_a_loss[share] = summary.loc["Office Court", "Surplus"] - (
            lost_units * oc_partner_per_unit
        )

    # --- 4. River Steps weather/music sensitivities ---
    rain = event_gap(ev, "River Steps", "Rain")
    music = event_gap(ev, "River Steps", "Music")

    # --- 5. Direct-only / partner-only ---
    single_channel = {}
    for site in SITE_ORDER:
        e = ev[ev["Site"].eq(site)]
        fees = PILOT_FEES[site]
        fixed = fees["venue"] + fees["partner_fee"] + OPS_COST + e["Marketing_INR"].sum()
        single_channel[site] = {
            "direct_only_surplus": e["Direct_contribution"].sum() - fixed,
            "partner_only_surplus": e["Partner_net_contribution"].sum() - fixed,
        }

    # --- long-format summary for the report ---
    rows = []
    for site in SITE_ORDER:
        rows.append(
            {
                "Test": "Pilot baseline surplus",
                "Site": site,
                "Metric": "INR",
                "Value": summary.loc[site, "Surplus"],
            }
        )
        r = event_tbl[event_tbl["Site"].eq(site)].iloc[0]
        rows.append(
            {
                "Test": "Event normalised surplus",
                "Site": site,
                "Metric": "INR",
                "Value": r["Normalised_surplus"],
            }
        )
        rows.append(
            {
                "Test": "Direct-only surplus",
                "Site": site,
                "Metric": "INR",
                "Value": single_channel[site]["direct_only_surplus"],
            }
        )
        rows.append(
            {
                "Test": "Partner-only surplus",
                "Site": site,
                "Metric": "INR",
                "Value": single_channel[site]["partner_only_surplus"],
            }
        )
    for site in SITE_ORDER:
        rows.append(
            {
                "Test": "Leave-one-week-out wins",
                "Site": site,
                "Metric": "weeks out of 12",
                "Value": int(loo_wins.get(site, 0)),
            }
        )
    for share, value in partner_a_loss.items():
        rows.append(
            {
                "Test": f"Office Court lose {share:.0%} of Partner_A units",
                "Site": "Office Court",
                "Metric": "INR",
                "Value": value,
            }
        )
    rows.extend(
        [
            {"Test": "River Steps rain fix delta", "Site": "River Steps", "Metric": "INR", "Value": rain["delta"]},
            {"Test": "River Steps music removal delta", "Site": "River Steps", "Metric": "INR", "Value": music["delta"]},
            {"Test": "River Steps rain evenings", "Site": "River Steps", "Metric": "count", "Value": rain["n"]},
            {"Test": "River Steps music evenings", "Site": "River Steps", "Metric": "count", "Value": music["n"]},
        ]
    )
    pd.DataFrame(rows).to_csv(OUT_DIR / "robustness_summary.csv", index=False)

    pd.set_option("display.width", 240)
    pd.set_option("display.max_columns", 60)
    print("=== 1. Channel contribution after variable costs ===")
    print(channel.round(2).to_string(index=False))

    print("\n=== 2. Event normalisation ===")
    print(event_tbl.round(0).to_string(index=False))

    print("\n=== 3. Leave-one-week-out winners ===")
    print(loo.pivot(index="Week", columns="Site", values="Surplus").round(0).to_string())
    print("Wins:", loo_wins.to_dict())

    print("\n=== 4. Office Court Partner_A sensitivity ===")
    print(
        f"Partner_A={partner_a_units:.0f}/{partner_units:.0f} partner units "
        f"({partner_a_units / partner_units:.1%}); partner net/unit={oc_partner_per_unit:.2f}"
    )
    for share, value in partner_a_loss.items():
        print(f"  lose {share:.0%} of Partner_A units -> surplus {value:,.0f}")

    print("\n=== 5. River Steps weather/music sensitivity ===")
    print("Rain:", {k: round(v, 2) for k, v in rain.items()})
    print("Music:", {k: round(v, 2) for k, v in music.items()})

    print("\n=== 6. Single-channel stress ===")
    print(pd.DataFrame(single_channel).T.round(0).to_string())


if __name__ == "__main__":
    main()
