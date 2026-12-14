"""Held-out-day feature importance for film properties within stock-storage periods."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import Normalize

from campaign_repeatability import nitrogen_state
from stock_storage import CAPS


AGE = "polymer_solution_age_days"
DAY = "Experimental day"
BOTTLE = "Bottle prepared"
CAP = "Cap at use"
PRIMARY = ("Elastic Modulus", "Pore Fraction")
AGE_RESULTS = [
    "Full MAE", "Without age MAE", "Bottle-only MAE", "Age Δ MAE", "MAE saved (%)",
    "Age rank", "Ranked features", "Days age helped", "Median age slope/day", "Min slope/day",
    "Max slope/day", "Age Δ MAE (0.1× penalty)", "Age Δ MAE (10× penalty)",
]


def _fold_design(x, y, bottles, weights, train):
    """Impute and standardize from training films, allowing a separate intercept for each bottle."""
    centered = np.zeros_like(x)
    residual = np.empty_like(y)
    for bottle in np.unique(bottles):
        rows = bottles == bottle
        fit = rows & train
        known = np.isfinite(x[fit]).any(axis=0)
        # Where this bottle has no training readings, it supplies no contrast for that predictor.
        readings = x[np.ix_(rows, known)]
        medians = np.nanmedian(x[np.ix_(fit, known)], axis=0)
        filled = np.where(np.isfinite(readings), readings, medians)
        center = np.average(filled[train[rows]], axis=0, weights=weights[fit])
        centered[np.ix_(rows, known)] = filled - center
        residual[rows] = y[rows] - np.average(y[fit], weights=weights[fit])
    scale = np.sqrt(np.average(centered[train] ** 2, axis=0, weights=weights[train]))
    magnitude = np.max(np.where(np.isfinite(x[train]), np.abs(x[train]), 0.), axis=0)
    active = scale > 1e-12 * np.maximum(1., magnitude)
    return centered / np.where(active, scale, 1.), residual, scale, active


def _ridge(gram, rhs, keep, alpha):
    coef = np.zeros(len(keep))
    system = gram[np.ix_(keep, keep)] + alpha * np.eye(keep.sum())
    coef[keep] = np.linalg.solve(system, rhs[keep])
    return coef


def _score_days(frame, keys, response, alpha):
    """Refit full and omitted-feature models on identical folds. All errors are paired by day."""
    x = frame[keys].to_numpy(dtype=float)
    y = frame[response].to_numpy(dtype=float)
    days, dates = pd.factorize(frame[DAY], sort=True)
    bottles = frame[BOTTLE].to_numpy()
    weights = 1. / np.bincount(days)[days]
    age = keys.index(AGE)
    omitted_errors, active_folds, day_records = [], [], []
    for day, date in enumerate(dates):
        test = days == day
        train = ~test
        z, residual, scale, active = _fold_design(x, y, bottles, weights, train)
        weighted = z[train].T * weights[train]
        gram, rhs = weighted @ z[train], weighted @ residual[train]

        def score(keep, penalty):
            coef = _ridge(gram, rhs, keep, penalty)
            mae = np.mean(np.abs(residual[test] - z[test] @ coef))
            return mae, coef

        full, coef = score(active, alpha)
        without = np.full(len(keys), full)
        for j in np.flatnonzero(active):
            keep = active.copy()
            keep[j] = False
            without[j], _ = score(keep, alpha)
        record = {
            DAY: date, "Held-out films": int(test.sum()), "Youngest (d)": x[test, age].min(),
            "Oldest (d)": x[test, age].max(), "Bottle-only MAE": np.abs(residual[test]).mean(),
            "Full MAE": full, "Without age MAE": without[age], "Age Δ MAE": without[age] - full,
            "Age slope/day": coef[age] / scale[age] if active[age] else np.nan,
        }
        keep = active.copy()
        keep[age] = False
        for factor in (.1, 10):
            reduced, _ = score(keep, alpha * factor)
            complete, _ = score(active, alpha * factor)
            record[f"Age Δ MAE ({factor:g}× penalty)"] = reduced - complete
        day_records.append(record)
        omitted_errors.append(without)
        active_folds.append(active)
    return pd.DataFrame(day_records), np.array(omitted_errors), np.array(active_folds)


def storage_feature_importance(films, history, features, properties, units, *, alpha=1.):
    """Return age diagnostics, complete feature rankings and held-out-day age comparisons."""
    keys = list(features)
    if AGE not in keys or not np.isfinite(alpha) or alpha <= 0:
        raise ValueError("Supply stock age among the predictors and a positive finite ridge penalty.")
    data = films.merge(history[["Film", CAP, BOTTLE, DAY]], left_on="condition", right_on="Film",
                       how="left", validate="one_to_one")
    if "nitrogen" in keys:
        data["nitrogen"] = data["nitrogen"].map(nitrogen_state)
    data[keys] = data[keys].apply(pd.to_numeric, errors="coerce").replace([np.inf, -np.inf], np.nan)
    if data[[CAP, BOTTLE, DAY, AGE]].isna().any().any():
        raise ValueError("Every trend film needs its recorded stock age and assigned bottle, day and cap.")
    age_rows, ranking_tables, day_tables = [], [], []
    for prop in dict.fromkeys(properties):
        response = prop + " Mean"
        target = pd.to_numeric(data[response], errors="coerce")
        data[response] = target.where(np.isfinite(target)) * (100 if prop == "Pore Fraction" else 1)
        unit = "pp" if prop == "Pore Fraction" else units.get(prop, "dimensionless")
        for cap in CAPS:
            observed = data.loc[data[CAP].eq(cap) & data[response].notna()]
            # A training intercept must be available for every bottle on the held-out day.
            fit = observed.loc[observed.groupby(BOTTLE)[DAY].transform("nunique").ge(2)]
            row = {CAP: cap, "Response": prop, "Unit": unit, "Films": len(observed),
                   "Days": observed[DAY].nunique(), "Ages": observed[AGE].nunique(),
                   "Bottles": observed[BOTTLE].nunique(), "Films scored": 0, "Days scored": 0}
            age_rows.append(row)
            if fit[DAY].nunique() < 3 or fit[AGE].nunique() < 3:
                row["Status"] = "Insufficient days or ages" if len(observed) else "No observations"
                continue
            days, without, active = _score_days(fit, keys, response, alpha)
            full = days["Full MAE"].mean()
            supported = active.sum(axis=0)
            ranking = pd.DataFrame({
                CAP: cap, "Response": prop, "Unit": unit, "Predictor": keys, "Feature": list(features.values()),
                "Δ MAE": np.where(supported > 0, (without - days[["Full MAE"]].to_numpy()).mean(axis=0), np.nan),
                "MAE without feature": np.where(supported > 0, without.mean(axis=0), np.nan),
                "Folds with variation": supported, "Days scored": len(days),
            })
            ranking["Rank"] = ranking["Δ MAE"].rank(ascending=False, method="min").astype("Int64")
            ranking_tables.append(ranking.sort_values("Rank", kind="stable"))
            day_tables.append(days.assign(**{CAP: cap, "Response": prop, "Unit": unit}))
            age_delta = days["Age Δ MAE"].mean()
            no_age = days["Without age MAE"].mean()
            slopes = days["Age slope/day"]
            row.update({
                "Status": "Scored", "Films scored": len(fit), "Days scored": len(days),
                "Full MAE": full, "Without age MAE": no_age, "Bottle-only MAE": days["Bottle-only MAE"].mean(),
                "Age Δ MAE": age_delta, "MAE saved (%)": 100 * age_delta / no_age if no_age else np.nan,
                "Age rank": ranking.loc[ranking["Predictor"].eq(AGE), "Rank"].iloc[0],
                "Ranked features": int((supported > 0).sum()), "Days age helped": int(days["Age Δ MAE"].gt(0).sum()),
                "Median age slope/day": slopes.median(), "Min slope/day": slopes.min(), "Max slope/day": slopes.max(),
                "Age Δ MAE (0.1× penalty)": days["Age Δ MAE (0.1× penalty)"].mean(),
                "Age Δ MAE (10× penalty)": days["Age Δ MAE (10× penalty)"].mean(),
            })
    age_columns = [CAP, "Response", "Unit", "Films", "Days", "Ages", "Bottles", "Films scored",
                   "Days scored", "Status", *AGE_RESULTS]
    rankings = pd.concat(ranking_tables, ignore_index=True) if ranking_tables else pd.DataFrame(columns=[
        CAP, "Response", "Unit", "Predictor", "Feature", "Δ MAE", "MAE without feature",
        "Folds with variation", "Days scored", "Rank"])
    days = pd.concat(day_tables, ignore_index=True) if day_tables else pd.DataFrame(columns=[
        DAY, "Held-out films", "Youngest (d)", "Oldest (d)", "Bottle-only MAE", "Full MAE",
        "Without age MAE", "Age Δ MAE", "Age slope/day", "Age Δ MAE (0.1× penalty)",
        "Age Δ MAE (10× penalty)", CAP, "Response", "Unit"])
    return pd.DataFrame(age_rows, columns=age_columns), rankings, days


def plot_primary_rankings(summary, rankings, features, material):
    """Show raw feature importance on separate outcome scales, with unsupported cells masked."""
    figure, axes = plt.subplots(1, 2, figsize=(11.8, 6.4), sharey=True, layout="constrained")
    cmap = plt.get_cmap("RdBu").with_extremes(bad="#eeeeee")
    labels = list(features.values())
    for ax, prop, unit in zip(axes, PRIMARY, ("bar", "pp")):
        values = pd.DataFrame(index=list(features), columns=list(CAPS), dtype=float)
        if not rankings.empty:
            part = rankings.loc[rankings["Response"].eq(prop)]
            values.update(part.pivot(index="Predictor", columns=CAP, values="Δ MAE"))
        matrix = values.to_numpy()
        finite = np.abs(matrix[np.isfinite(matrix)])
        limit = max(finite.max(), 1e-10) if finite.size else 1.
        im = ax.imshow(matrix, aspect="auto", cmap=cmap, norm=Normalize(-limit, limit))
        for (i, j), value in np.ndenumerate(matrix):
            label = f"{value:+.2f}" if np.isfinite(value) else "—"
            ax.text(j, i, label, ha="center", va="center", fontsize=8.5,
                    color="white" if abs(value) > .62 * limit else "#242424")
        counts = summary.loc[summary["Response"].eq(prop)].set_index(CAP)["Days"]
        xticks = []
        for cap, short in zip(CAPS, ("Original", "Small holes", "With septum")):
            n = counts.get(cap, 0)
            xticks.append(f"{short}\n{n} {'day' if n == 1 else 'days'}")
        ax.set_xticks(range(len(CAPS)), xticks)
        ax.set_yticks(range(len(labels)), labels)
        ax.tick_params(length=0)
        ax.set_title(prop)
        figure.colorbar(im, ax=ax, location="bottom", shrink=.85, pad=.04,
                        label=f"Change in held-out MAE on omission ({unit})")
    axes[0].get_yticklabels()[list(features).index(AGE)].set_fontweight("bold")
    figure.suptitle(f"{material} · Predictive importance within each cap period\n"
                    "Positive values favor including the feature. Dashes mark insufficient support.", fontsize=13)
    return figure
