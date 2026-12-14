"""Regression checks for the day-held-out aging analysis used by both trend notebooks."""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "EVALUATE"))
from stock_feature_importance import AGE, BOTTLE, CAP, CAPS, DAY, PRIMARY, storage_feature_importance


FEATURES = {AGE: "Stock age", "recipe": "Recipe setting", "bottle_setting": "Bottle setting",
            "never_measured": "Unrecorded"}
UNITS = {"Elastic Modulus": "bar", "Pore Fraction": "dimensionless"}


def observation(bottle, age, rep=0, cap=CAPS[0]):
    prepared = pd.Timestamp("2026-08-01") + pd.Timedelta(days=14*bottle)
    return {
        "condition": f"film-{bottle}-{age}-{rep}", CAP: cap, BOTTLE: prepared,
        DAY: prepared + pd.Timedelta(days=age), AGE: float(age), "recipe": float(rep),
        "bottle_setting": 20.*bottle if rep == 0 else np.nan, "never_measured": np.nan,
        "Elastic Modulus Mean": 100. + 300*bottle + 10*age + 4*rep,
        "Pore Fraction Mean": .3 + .05*bottle + .01*age + .005*rep,
    }


def analyze(rows, *, features=FEATURES, alpha=1.):
    combined = pd.DataFrame(rows)
    history = combined[["condition", CAP, BOTTLE, DAY]].rename(columns={"condition": "Film"})
    films = combined.drop(columns=[CAP, BOTTLE, DAY])
    return storage_feature_importance(films, history, features, PRIMARY, UNITS, alpha=alpha)


class TestStockFeatureImportance(unittest.TestCase):
    def test_adjusted_slopes_rank_and_units_with_two_bottles(self):
        rows = [observation(b, age, rep) for b in (0, 1) for age in range(5) for rep in (0, 1)]
        summary, ranking, _ = analyze(rows, alpha=1e-8)
        complete = summary.loc[summary[CAP].eq(CAPS[0])].set_index("Response")
        for prop, slope, unit in [("Elastic Modulus", 10., "bar"), ("Pore Fraction", 1., "pp")]:
            r = complete.loc[prop]
            self.assertEqual((r["Films"], r["Days"], r["Ages"], r["Bottles"]), (20, 10, 5, 2))
            self.assertEqual((r["Age rank"], r["Ranked features"], r["Unit"]), (1, 2, unit))
            self.assertAlmostEqual(r["Median age slope/day"], slope, places=6)
            self.assertLess(r["Full MAE"], 1e-6)
            self.assertGreater(r["Age Δ MAE"], 0.)
        fixed = ranking.loc[ranking["Predictor"].isin(["bottle_setting", "never_measured"])]
        self.assertTrue(fixed["Δ MAE"].isna().all() and fixed["Rank"].isna().all())
        self.assertTrue(fixed["Folds with variation"].eq(0).all())

    def test_analytical_day_blocked_fit_is_invariant_to_more_casts_on_one_day(self):
        rows = [observation(0, age) for age in range(3)]
        rows.extend({**rows[0], "condition": f"extra-{i}"} for i in range(23))
        summary, _, days = analyze(rows, features={AGE: "Stock age"})
        modulus = days.loc[days["Response"].eq("Elastic Modulus")].sort_values(DAY)
        self.assertEqual(modulus["Held-out films"].tolist(), [24, 1, 1])
        # Two equally weighted training days, unit-variance age and penalty one shrink the slope by 2/3.
        np.testing.assert_allclose(modulus["Age slope/day"], 20/3)
        np.testing.assert_allclose(modulus["Without age MAE"], [15, 0, 15])
        np.testing.assert_allclose(modulus["Full MAE"], [5, 0, 5])
        age = summary.loc[summary[CAP].eq(CAPS[0]) & summary["Response"].eq("Elastic Modulus")].iloc[0]
        self.assertAlmostEqual(age["Age Δ MAE"], 20/3)
        self.assertEqual(age["Days age helped"], 2)

    def test_single_day_bottles_and_missing_responses_do_not_supply_validation_days(self):
        rows = [observation(0, age) for age in range(3)] + [observation(1, 0), observation(2, 3, cap=CAPS[2])]
        rows[2]["Pore Fraction Mean"] = np.inf
        summary, _, days = analyze(rows)
        modulus, pore = (summary.loc[summary[CAP].eq(CAPS[0]) & summary["Response"].eq(prop)].iloc[0]
                         for prop in PRIMARY)
        self.assertEqual((modulus["Films"], modulus["Films scored"], modulus["Days scored"]), (4, 3, 3))
        self.assertEqual((pore["Films"], pore["Days scored"]), (3, 0))
        self.assertTrue(np.isnan(pore["Age Δ MAE"]))
        self.assertTrue(days["Response"].eq("Elastic Modulus").all())
        sparse, ranks, held_out = analyze(rows[-1:])
        self.assertTrue(ranks.empty and held_out.empty)
        self.assertTrue(sparse["Age Δ MAE"].isna().all())
        self.assertEqual(set(sparse["Status"]), {"No observations", "Insufficient days or ages"})

    def test_negative_importance_and_training_only_imputation(self):
        rows = [observation(0, age) for age in range(5)]
        for age, row in enumerate(rows):
            row["Elastic Modulus Mean"] = 100. if age == 0 or age == 4 else 0.
        summary, _, _ = analyze(rows, features={AGE: "Stock age"})
        r = summary.loc[summary[CAP].eq(CAPS[0]) & summary["Response"].eq("Elastic Modulus")].iloc[0]
        self.assertLess(r["Age Δ MAE"], 0.)

        for row, setting in zip(rows, [np.nan, 1., 3., np.nan, 100.]):
            row["recipe"] = setting
        _, _, missing = analyze(rows)
        rows[3]["recipe"] = 2.  # Median for this bottle when its final day is held out.
        rows[0]["recipe"] = 2.
        _, _, filled = analyze(rows)
        last = max(row[DAY] for row in rows)
        np.testing.assert_allclose(missing.loc[missing[DAY].eq(last), "Full MAE"],
                                   filled.loc[filled[DAY].eq(last), "Full MAE"])

    def test_missing_stock_age_is_never_imputed(self):
        rows = [observation(0, age) for age in range(4)]
        rows[0][AGE] = np.inf
        with self.assertRaisesRegex(ValueError, "recorded stock age"):
            analyze(rows)


if __name__ == "__main__":
    unittest.main()
