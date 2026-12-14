"""Descriptive stock-storage comparisons for the selected campaign-trend films."""
from itertools import combinations

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
import numpy as np
import pandas as pd
from scipy.stats import theilslopes

from pareto_candidate_selection import recorded_settings
from pareto_reproduction import FIELDS


SMALL_HOLES = pd.Timestamp("2026-10-14")
SEPTUM = pd.Timestamp("2026-11-05")
CAPS = ("Original cap", "Small-hole cap", "Small-hole cap + septum")
MODULUS = "Elastic modulus (bar)"
PORE = "Pore fraction (%)"
PRIMARY = [MODULUS, PORE]
MEASURES = {MODULUS: "Elastic Modulus Mean", PORE: "Pore Fraction Mean",
            "Yield strength (bar)": "Yield Strength Mean", "Thickness (µm)": "Thickness Mean"}
BOTTLE_PERIOD = ["Cap at use", "Bottle prepared"]
AGE = "Stock age (d)"


def _cap(dates):
    labels = np.select([dates < SMALL_HOLES, dates < SEPTUM], CAPS[:2], default=CAPS[2])
    return pd.Categorical(labels, categories=CAPS, ordered=True)


def storage_history(films):
    """Assign date-based cap histories without changing the measured film records."""
    used = pd.to_datetime(films["effective_sample_date"]).dt.normalize()
    prepared = pd.to_datetime(films["stock_solution_prepared"]).dt.normalize()
    age = (used - prepared).dt.days
    if age.isna().any() or age.lt(0).any() or not age.eq(films["polymer_solution_age_days"]).all():
        raise ValueError("Stock ages must agree with the notebook's preparation and experimental dates.")
    # A bottle already in use keeps the age it accumulated under earlier caps.
    current_cap_start = prepared.copy()
    for change in (SMALL_HOLES, SEPTUM):
        current_cap_start = current_cap_start.mask((prepared < change) & (used >= change), change)
    history = pd.DataFrame({
        "Film": films["condition"], "Experimental day": used, "Bottle prepared": prepared,
        "Cap at preparation": _cap(prepared), "Cap at use": _cap(used), AGE: age,
        "Days under prior caps": (current_cap_start - prepared).dt.days,
        "Days under current cap": (used - current_cap_start).dt.days,
        "Acquisition": films["screening_phase"], "Screening": films["screening_basis"],
    })
    for label, column in MEASURES.items():
        values = pd.to_numeric(films[column], errors="coerce")
        history[label] = values.where(np.isfinite(values))
    history[PORE] *= 100
    # Same recipe requires complete recorded chemistry AND all recorded process settings.
    settings = recorded_settings(films)
    signatures = {name: tuple(row[k] for k in FIELDS) for name, row in settings.items()
                  if all(row[k] is not None for k in FIELDS)}
    history["Recipe"] = history["Film"].map(signatures)
    return history


def _span(days):
    low, high = int(days.min()), int(days.max())
    return str(low) if low == high else f"{low}–{high}"


def bottle_coverage(history):
    return history.groupby(BOTTLE_PERIOD, observed=True).agg(**{
        "Cap at preparation": ("Cap at preparation", "first"),
        "Films": ("Film", "size"), "Distinct ages": (AGE, "nunique"),
        AGE: (AGE, _span), "Days under prior caps": ("Days under prior caps", "first"),
        "Days under current cap": ("Days under current cap", _span),
        "Films with complete recipe": ("Recipe", "count"),
        "Acquisition": ("Acquisition", lambda x: ", ".join(pd.unique(x))),
        "Screening": ("Screening", lambda x: ", ".join(pd.unique(x))),
    })


def period_levels(history):
    """Film-level medians and interquartile ranges, including empty periods."""
    def median_iqr(values):
        finite = values.dropna()
        if finite.empty:
            return "—"
        if len(finite) == 1:
            return f"{finite.iloc[0]:.1f} (n=1)"
        q1, median, q3 = finite.quantile([.25, .5, .75])
        count = f" (n={len(finite)})" if len(finite) < len(values) else ""
        return f"{median:.1f} [{q1:.1f}, {q3:.1f}]{count}"

    periods = history.groupby("Cap at use", observed=False)
    table = periods[list(MEASURES)].agg(median_iqr)
    table.insert(0, "Films", periods.size())
    return table


def bottle_day_medians(history):
    return history.groupby([*BOTTLE_PERIOD, AGE], observed=True)[PRIMARY].median().reset_index()


def aging_slopes(daily):
    """Theil–Sen slopes of bottle-day medians with a leave-one-age-out sensitivity range."""
    records = []
    for (cap, bottle), group in daily.groupby(BOTTLE_PERIOD, observed=True):
        for prop in PRIMARY:
            points = group.dropna(subset=[prop]).sort_values(AGE)
            x, y = points[AGE].to_numpy(), points[prop].to_numpy()
            slope = intercept = low = high = np.nan
            if len(x) >= 3:
                slope, intercept = theilslopes(y, x, method="joint")[:2]
            if len(x) >= 4:
                omitted = [theilslopes(y[x != day], x[x != day]).slope for day in x]
                low, high = min(omitted), max(omitted)
            records.append((cap, bottle, prop, len(x), slope, intercept, low, high))
    return pd.DataFrame(records, columns=[*BOTTLE_PERIOD, "Response", "Distinct ages",
                        "Slope per day", "Intercept", "Omit-one-age min", "Omit-one-age max"])


def compare_at_shared_ages(history, daily):
    """Compare two bottle-periods at the same observed ages and estimate how their gap changes."""
    records = []
    profiles = daily.set_index([*BOTTLE_PERIOD, AGE])[PRIMARY].sort_index()
    for (early, left), (late, right) in combinations(history.groupby(BOTTLE_PERIOD, observed=True, sort=True), 2):
        if early[0] == late[0]:
            continue
        # Hold the two bottle identities fixed across ages. The direction is later cap minus earlier cap.
        difference = profiles.loc[late] - profiles.loc[early]
        shared = sorted(set(left[AGE]) & set(right[AGE]))
        difference = difference.reindex(shared)
        delta = difference.mean()
        trend = {}
        for prop in PRIMARY:
            gaps = difference[prop].dropna()
            trend[prop] = theilslopes(gaps, gaps.index).slope if len(gaps) >= 3 else np.nan
        recipe_cells = [set(zip(known[AGE], known["Recipe"])) for known in
                        (left.dropna(subset=["Recipe"]), right.dropna(subset=["Recipe"]))]
        records.append((f"{early[0]} · {early[1]:%Y-%m-%d}", f"{late[0]} · {late[1]:%Y-%m-%d}",
                        ", ".join(str(d) for d in shared) or "—",
                        f"{left[AGE].isin(shared).sum()} / {right[AGE].isin(shared).sum()}",
                        delta[MODULUS], delta[PORE], trend[MODULUS], trend[PORE],
                        len(recipe_cells[0] & recipe_cells[1])))
    columns = ["Earlier cap · bottle", "Later cap · bottle", "Shared ages (d)", "Films (earlier / later)",
               "Mean gap (bar)", "Mean gap (pp)", "Gap trend (bar/day)", "Gap trend (pp/day)",
               "Shared recipe–age cells"]
    return pd.DataFrame(records, columns=columns).set_index(columns[:2])


def changes_at_fixed_recipe(history):
    """Oldest minus youngest age medians for the same bottle, period and complete nominal recipe."""
    records = []
    for (cap, bottle, _), group in history.groupby([*BOTTLE_PERIOD, "Recipe"], observed=True, sort=False):
        by_age = group.groupby(AGE)
        if by_age.ngroups < 2:
            continue
        medians = by_age[PRIMARY].median()
        young, old = medians.index[[0, -1]]
        delta = medians.loc[old] - medians.loc[young]
        counts = by_age.size()
        records.append((cap, bottle, group["Film"].iloc[0], young, old, by_age.ngroups,
                        f"{counts[young]} / {counts[old]}", delta[MODULUS], delta[PORE]))
    return pd.DataFrame(records, columns=[*BOTTLE_PERIOD, "Example film", "Youngest (d)", "Oldest (d)",
                        "Distinct ages", "Films (young / old)", "Δ modulus (bar)", "Δ pore fraction (pp)"])


def plot_storage_aging(history, daily, slopes, material):
    bottles = sorted(history["Bottle prepared"].unique())
    palette = ("#0072B2", "#D55E00", "#00816C", "#8B4B91", "#927122", "#374A62")
    colors = {bottle: palette[i % len(palette)] for i, bottle in enumerate(bottles)}
    figure, axes = plt.subplots(2, 3, figsize=(12, 6.6), sharex=True, sharey="row")
    for col, cap in enumerate(CAPS):
        panel = history.loc[history["Cap at use"].eq(cap)]
        axes[0, col].set_title(f"{cap}\n{len(panel)} {'film' if len(panel) == 1 else 'films'}")
        for row, prop in enumerate(PRIMARY):
            ax = axes[row, col]
            ax.grid(axis="both", alpha=.18)
            ax.set_axisbelow(True)
            ax.xaxis.set_major_locator(MaxNLocator(nbins=6, integer=True))
            if col == 0:
                ax.set_ylabel(prop)
            for bottle, group in panel.groupby("Bottle prepared"):
                color = colors[bottle]
                points = daily.loc[daily["Cap at use"].eq(cap) & daily["Bottle prepared"].eq(bottle)].dropna(subset=[prop])
                ax.scatter(group[AGE], group[prop], s=21, color=color, alpha=.38, edgecolor="none")
                ax.scatter(points[AGE], points[prop], marker="D", s=34, color=color, edgecolor="white", linewidth=.6, zorder=3)
                fit = slopes.loc[slopes["Cap at use"].eq(cap) & slopes["Bottle prepared"].eq(bottle)
                                 & slopes["Response"].eq(prop)].iloc[0]
                if pd.notna(fit["Slope per day"]):
                    limits = np.array([points[AGE].min(), points[AGE].max()])
                    ax.plot(limits, fit["Intercept"] + fit["Slope per day"] * limits, color=color, lw=1.7)
    handles = [Line2D([], [], lw=3, color=colors[b], label=pd.Timestamp(b).strftime("%b %d, %Y")) for b in bottles]
    figure.legend(handles=handles, title="Stock preparation date", loc="lower center", ncol=max(1, min(len(bottles), 5)),
                  frameon=False)
    marks = [Line2D([], [], linestyle="none", marker="o", color=".55", label="Individual film"),
             Line2D([], [], linestyle="none", marker="D", color=".25", label="Median at each age"),
             Line2D([], [], color=".25", label="Within-bottle aging trend")]
    figure.legend(handles=marks, loc="upper center", bbox_to_anchor=(.5, .951), ncol=3, frameon=False, fontsize=9)
    figure.suptitle(f"{material} · Film properties versus stock age", fontsize=15)
    figure.supxlabel("Stock age on the experimental day (days since preparation)", y=.11)
    figure.subplots_adjust(left=.08, right=.99, top=.81, bottom=.21, wspace=.12, hspace=.14)
    return figure
