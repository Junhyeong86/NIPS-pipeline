"""Read-only evidence summaries for the exposed 2026-11-30 restart inquiry."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[8]
OUT = Path(__file__).resolve().parent
INPUTS = {}


def read(relative):
    path = ROOT / relative
    raw = path.read_bytes()
    INPUTS[relative] = sha256(raw).hexdigest()
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def number(value):
    try:
        result = float(value)
    except (ValueError, TypeError):
        return None
    return result if isfinite(result) else None


def summary(values):
    return {
        "n": len(values),
        "mean": mean(values) if values else None,
        "sample_sd": stdev(values) if len(values) > 1 else None,
        "min": min(values) if values else None,
        "max": max(values) if values else None,
    }


def correlation(xs, ys):
    if len(xs) < 3:
        return None
    a, b = mean(xs), mean(ys)
    numerator = sum((x - a) * (y - b) for x, y in zip(xs, ys))
    scale = (sum((x - a) ** 2 for x in xs) * sum((y - b) ** 2 for y in ys)) ** 0.5
    return numerator / scale if scale else None


warm = read("data/warm_start/polysulfone_polarclean.csv")
features = (
    "polymer_wt", "mixing_temp", "bath_temp", "pullcast_speed",
    "coupon_to_bath_wait_time", "nips_bath_wait_time",
)
endpoints = ("Elastic Modulus Mean", "Pore Fraction Mean")
associations = []
for scope in ("all", "water", *sorted({row["campaign"] for row in warm})):
    selected = [
        row for row in warm
        if scope == "all"
        or (scope == "water" and number(row["nips_bath_solvent_wt_percent"]) == 0)
        or row["campaign"] == scope
    ]
    for feature in features:
        for endpoint in endpoints:
            pairs = [(number(row[feature]), number(row[endpoint])) for row in selected]
            pairs = [(x, y) for x, y in pairs if x is not None and y is not None]
            associations.append({
                "scope": scope,
                "feature": feature,
                "endpoint": endpoint,
                "n": len(pairs),
                "pearson_r": correlation([x for x, y in pairs], [y for x, y in pairs]),
            })
with (OUT / "warm_start_associations.csv").open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=associations[0].keys())
    writer.writeheader()
    writer.writerows(associations)

controls = (*features, "additive_wt", "nitrogen", "nips_bath_solvent_wt_percent", "campaign")
local_rows = []
local_names = {
    "14-0add-10deg-cosolv-none-bathSolv-none-0wt-200s-N2-1500s",
    "17-0add-20deg-cosolv-none-bathSolv-none-0wt-120s-N2-1800s",
    "17-0add-16deg-cosolv-none-bathSolv-none-0wt-120s-N2-1800s",
    "14p5-0add-9deg-cosolv-none-bathSolv-none-0wt-200s-N2-1600s",
    "14p5-0add-6deg-cosolv-none-bathSolv-none-0wt-200s-N2-1600s",
}
for row in warm:
    concentration_control = (
        row["name"].startswith("14p5-0add-10deg-cosolv-none-bathSolv-none-0wt-200s-N2-1500s")
    )
    if row["name"] in local_names or concentration_control:
        local_rows.append({
            key: row[key] for key in ("name", "source_name", "source_csv", "stock_solution_batch",
                                     *controls, *endpoints)
        })
with (OUT / "local_condition_rows.csv").open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=local_rows[0].keys())
    writer.writeheader()
    writer.writerows(local_rows)

single_factor_groups = {}
for factor in (*features, "nitrogen"):
    grouped = defaultdict(list)
    for row in warm:
        if number(row["nips_bath_solvent_wt_percent"]) != 0:
            continue
        key = tuple(number(row[field]) if number(row[field]) is not None else row[field]
                    for field in controls if field != factor)
        grouped[key].append(row)
    single_factor_groups[factor] = [
        [row["name"] for row in group]
        for group in grouped.values()
        if len({row[factor] for row in group}) > 1
    ]

films = []
groups = defaultdict(list)
for bath in ("psf-water", "psf-bath-10wt"):
    base = "data/results/begins_psf-reproducibility-2026-11-16/" + bath
    reproduced = read(base + "/reproduce.csv")
    punches = read(base + "/reps.csv")
    # Aggregate tables contain pre/post variants. Use one selected row per film.
    for row in reproduced:
        sites = [punch for punch in punches if punch["name"].split(" | ")[0] == row["name"]]
        good = sum(punch["Good Fit"] == "True" for punch in sites)
        candidate = row["name"].split("_")[-2]
        film = {
            "bath": bath,
            "candidate": candidate,
            "name": row["name"],
            "good_fit_punches": good,
            "total_punches": len(sites),
            "modulus_bar": number(row[endpoints[0]]),
            "pore_fraction": number(row[endpoints[1]]),
            "cv": number(row["CV Mean"]),
            "discard_reasons": row["Discarded Fit Reasons"],
        }
        films.append(film)
        groups[(bath, candidate)].append(film)
with (OUT / "recast_films.csv").open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=films[0].keys())
    writer.writeheader()
    writer.writerows(films)

recast = []
for (bath, candidate), group in groups.items():
    record = {"bath": bath, "candidate": candidate, "total_films": len(group)}
    for subset in ("finite", "two_good_punches"):
        retained = [
            row for row in group
            if row["modulus_bar"] is not None and row["pore_fraction"] is not None
            and (subset == "finite" or row["good_fit_punches"] >= 2)
        ]
        record[subset] = {
            key: summary([row[key] for row in retained])
            for key in ("modulus_bar", "pore_fraction")
        }
    recast.append(record)

report = {
    "warm_start_rows": len(warm),
    "warm_start_campaigns": dict(Counter(row["campaign"] for row in warm)),
    "warm_start_bath_wt": dict(Counter(row["nips_bath_solvent_wt_percent"] for row in warm)),
    "recasts": recast,
    "same_campaign_water_single_factor_groups": single_factor_groups,
    "input_sha256": INPUTS,
    "method": (
        "Pearson correlations are descriptive selected-history associations. Recast means and "
        "sample SD use one selected reproduce.csv row per film. Two-good-punch sensitivity "
        "uses archived reps.csv Good Fit=True, without new manual position acceptance. "
        "No refitting, imputation or data writes."
    ),
}
(OUT / "evidence_summary.json").write_text(
    json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8",
)
print("Summarized 119 historical films and 23 independent recasts in attempt artifacts.")
