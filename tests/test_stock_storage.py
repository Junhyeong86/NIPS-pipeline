"""Stock changes, day weighting and observed-age comparisons in the trend notebooks."""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "EVALUATE"))
from stock_storage import (
    CAPS, MODULUS, aging_slopes, bottle_day_medians, changes_at_fixed_recipe,
    compare_at_shared_ages, period_levels, storage_history,
)


def film(name, prep, age, modulus, pore=.4, speed=15):
    prepared = pd.Timestamp(prep)
    return {
        "condition": "fixture-storage-" + name, "stock_solution_prepared": prepared,
        "effective_sample_date": prepared + pd.Timedelta(days=age), "polymer_solution_age_days": age,
        "screening_phase": "Exploration", "screening_basis": "Reviewed positions",
        "Elastic Modulus Mean": modulus, "Pore Fraction Mean": pore,
        "Yield Strength Mean": 22., "Thickness Mean": 120.,
        "polymer_type": "Primospire", "solvent_type": "NMP", "polymer_wt": 17, "additive_wt": 0,
        "mixing_temp": 25, "bath_temp": 10, "pullcast_speed": speed, "nitrogen": True,
        "coupon_to_bath_wait_time": 60, "nips_bath_wait_time": 1800, "cosolvent_type": "none",
        "nips_bath_solvent": "none", "nips_bath_solvent_wt_percent": 0,
    }


class StockStorageTests(unittest.TestCase):
    def test_cap_at_use_and_elapsed_days_across_both_changeovers(self):
        films = pd.DataFrame([film(str(d), "2026-10-05", d, 200.) for d in [8, 9, 30, 31]]
                             + [film("crossover", "2026-10-29", 11, 200.), film("new", "2026-11-05", 0, 200.)])
        before = films.copy(deep=True)
        h = storage_history(films)
        self.assertEqual(h["Cap at use"].tolist(), [CAPS[i] for i in (0, 1, 1, 2, 2, 2)])
        self.assertEqual(h["Cap at preparation"].tolist(), [CAPS[i] for i in (0, 0, 0, 0, 1, 2)])
        self.assertEqual(h["Days under prior caps"].tolist(), [0, 9, 9, 31, 7, 0])
        self.assertEqual(h["Days under current cap"].tolist(), [8, 0, 21, 0, 4, 0])
        pd.testing.assert_frame_equal(before, films)
        films.loc[0, "polymer_solution_age_days"] += 1
        with self.assertRaisesRegex(ValueError, "Stock ages"):
            storage_history(films)

    def test_same_day_films_and_different_bottles_do_not_supply_extra_ages(self):
        rows = [film(str(d), "2026-09-01", d, 100 + 10*d) for d in range(4)]
        rows += [film("first-extra", "2026-09-01", 0, 100.), film("first-high", "2026-09-01", 0, 900.)]
        rows += [film("other", "2026-09-14", 1, 800.)]
        h = storage_history(pd.DataFrame(rows))
        daily = bottle_day_medians(h)
        slopes = aging_slopes(daily).query("Response == @MODULUS").set_index("Bottle prepared")
        self.assertEqual(len(daily), 5)
        self.assertEqual(daily.loc[daily["Stock age (d)"].eq(0), MODULUS].item(), 100.)
        first = slopes.loc["2026-09-01"]
        self.assertEqual(first["Distinct ages"], 4)
        self.assertEqual(first["Slope per day"], 10.)
        self.assertEqual(first["Omit-one-age min"], first["Omit-one-age max"])
        self.assertTrue(np.isnan(slopes.loc["2026-09-14", "Slope per day"]))
        self.assertEqual(period_levels(h)["Films"].tolist(), [7, 0, 0])
        self.assertTrue(compare_at_shared_ages(h, daily).empty)

    def test_bottle_pairs_compare_only_shared_ages_and_complete_recipes(self):
        rows = [film("old" + str(d), "2026-10-01", d, 100 + 2*d, pore=.3) for d in (1, 3, 5)]
        rows += [film("small" + str(d), "2026-10-17", d, 110 + 4*d, pore=.32,
                      speed=None if d == 3 else 15) for d in (1, 3, 5)]
        rows += [film("extra" + str(i), "2026-10-17", 1, 114., pore=.32) for i in range(8)]
        rows += [film("unshared", "2026-10-01", 6, 900., speed=25), film("septum", "2026-11-05", 2, 100.)]
        h = storage_history(pd.DataFrame(rows))
        comparisons = compare_at_shared_ages(h, bottle_day_medians(h))
        matched = comparisons.iloc[0]
        self.assertEqual(matched["Shared ages (d)"], "1, 3, 5")
        self.assertEqual(matched["Films (earlier / later)"], "3 / 11")
        self.assertAlmostEqual(matched["Mean gap (bar)"], 16.)
        self.assertAlmostEqual(matched["Gap trend (bar/day)"], 2.)
        self.assertAlmostEqual(matched["Mean gap (pp)"], 2.)
        self.assertEqual(matched["Shared recipe–age cells"], 2)
        self.assertTrue(comparisons.iloc[1:]["Mean gap (bar)"].isna().all())
        changes = changes_at_fixed_recipe(h).set_index("Cap at use")
        self.assertEqual(changes.loc[CAPS[0], "Δ modulus (bar)"], 8.)
        self.assertEqual(changes.loc[CAPS[1], "Films (young / old)"], "9 / 1")
        self.assertEqual(changes.loc[CAPS[1], "Distinct ages"], 2)
        self.assertEqual(len(changes), 2)


if __name__ == "__main__":
    unittest.main()
