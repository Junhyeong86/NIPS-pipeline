"""Geometric invariants and frozen-film checks for the Chapter 5 processing envelope."""
import math
import sys
import unittest
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

CHAPTER = Path(__file__).resolve().parents[1] / "thesis/chapters/membrane-sdl"
sys.path.insert(0, str(CHAPTER / "analysis"))
from processing_volume import BATH, GAS, HOLD, SETTINGS, archived_points, hull_volume, measure_volumes
from ridge_feature_data import RECIPE, read_castings


def films(points, gases=None, baths=None):
    data = pd.DataFrame(points, columns=list(SETTINGS), dtype=float)
    data[GAS] = 0 if gases is None else gases
    data[BATH] = 0 if baths is None else baths
    data["additive_wt"] = 0
    data["phase"] = "Exploration"
    data["chemistry"] = "test"
    data["film_number"] = np.arange(1, len(data) + 1)
    data["record_id"] = [f"T{idx}" for idx in data.film_number]
    return data


class ProcessingVolumeTests(unittest.TestCase):
    def test_six_dimensional_simplex_and_flat_prefix(self):
        points = np.vstack([np.zeros(6), np.eye(6)])
        rank, volume = hull_volume(points)
        self.assertEqual(rank, 6)
        self.assertAlmostEqual(volume, 1 / math.factorial(6))
        rank, volume = hull_volume(points[:-1])
        self.assertEqual((rank, volume), (5, 0.))
        self.assertEqual(hull_volume(np.repeat(points[:1], 9, axis=0)), (0, 0.))

    def test_unit_hypercube_separate_categories_and_unchanged_repeat(self):
        cube = np.array(list(product((0., 1.), repeat=6)))
        data = films(np.vstack([cube, cube[-1], cube[0]]))
        data.loc[len(data)-1, [GAS, BATH]] = [1, 10]
        trajectory, strata, _ = measure_volumes(data)
        # Full unit hypercube in air/water. One point in nitrogen/10% and two unvisited cells.
        np.testing.assert_allclose(trajectory.iloc[-3:].box_fraction, .25)
        self.assertAlmostEqual(trajectory.iloc[-1].physical_volume, 1.)
        self.assertEqual(len(strata), 4 * len(data))
        self.assertEqual(trajectory.iloc[-2].unique_recipes, len(cube))
        self.assertEqual(trajectory.iloc[-1].unique_recipes, len(cube)+1)
        last = strata[strata.film_number.eq(len(data))]
        self.assertEqual(sorted(last.affine_rank), [0, 0, 0, 6])
        self.assertTrue(np.all(np.diff(trajectory.box_fraction) >= -1e-13))

    def test_fixed_scaling_and_physical_volume_jacobian(self):
        base = films(np.vstack([np.zeros(6), np.eye(6)]))
        converted = base.copy()
        factors = [2, 1.8, 1.8, 10, 60, 60]
        offsets = [0, 32, 32, 0, 0, 0]
        for key, multiplier, offset in zip(SETTINGS, factors, offsets):
            converted[key] = converted[key] * multiplier + offset
        first = measure_volumes(base)[0]
        other = measure_volumes(converted)[0]
        np.testing.assert_allclose(first.box_fraction, other.box_fraction, rtol=1e-12)
        np.testing.assert_allclose(first.shared_zero_box_fraction, other.shared_zero_box_fraction)
        expected = np.prod(factors) / math.factorial(6)
        self.assertAlmostEqual(other.physical_volume.iloc[-1], expected)
        # An earlier flat prefix remains zero even when the final reference spans all six settings.
        self.assertTrue(other.physical_volume.iloc[:-1].eq(0.).all())

    def test_zero_duration_boundary_sensitivity(self):
        points = np.vstack([np.zeros(6), np.eye(6)])
        hold = list(SETTINGS).index(HOLD)
        # All six zero-hold face vertices in nitrogen, the one off-face vertex in air.
        data = films(points, gases=(points[:, hold] == 0).astype(int))
        trajectory, _, _ = measure_volumes(data)
        self.assertTrue(trajectory.box_fraction.eq(0).all())
        self.assertAlmostEqual(trajectory.shared_zero_box_fraction.iloc[-1], 1 / (2 * math.factorial(6)))

    def test_missing_settings_and_unknown_modes_raise(self):
        data = films(np.vstack([np.zeros(6), np.eye(6)]))
        data.loc[0, HOLD] = np.nan
        with self.assertRaisesRegex(ValueError, "finite"):
            measure_volumes(data)
        data.loc[0, HOLD] = 0
        data.loc[0, "phase"] = "another mode"
        with self.assertRaisesRegex(ValueError, "displayed search mode"):
            measure_volumes(data)

    def test_archive_pca_join_and_casting_order(self):
        here = CHAPTER / "analysis"
        cohort = pd.read_csv(here / "original_endpoint_trajectories.csv")
        scores = pd.read_csv(here / "original_pca_scores.csv")
        summary = pd.read_csv(here / "original_pca_summary.csv").set_index("chemistry")
        points = archived_points(cohort, scores, summary)
        self.assertEqual(points.groupby("chemistry").size().tolist(), [94, 60])
        scores.loc[scores.record_id.eq(points.record_id.iloc[0]), "search_film"] += 1
        with self.assertRaisesRegex(ValueError, "order or paired measurements"):
            archived_points(cohort, scores, summary)

    def test_archived_processing_inputs_and_pca_scaling_against_film_records(self):
        here = CHAPTER / "analysis"
        casting = read_castings(Path(__file__).resolve().parents[1]).set_index("record_id")
        films = pd.read_csv(here / "original_endpoint_trajectories.csv").set_index("record_id")
        np.testing.assert_array_equal(casting.loc[films.index, RECIPE], films[RECIPE])
        loadings = pd.read_csv(here / "original_pca_loadings.csv")
        scores = pd.read_csv(here / "original_pca_scores.csv").set_index("record_id")
        for material, coefficients in loadings.groupby("chemistry"):
            original = scores[scores.chemistry.eq(material)]
            observations = casting.loc[original.index, coefficients.setting].to_numpy()
            np.testing.assert_allclose(observations.mean(axis=0), coefficients.center, atol=1e-12)
            np.testing.assert_allclose(observations.std(axis=0), coefficients.scale, atol=1e-12)
            z = (observations - coefficients.center.to_numpy()) / coefficients.scale.to_numpy()
            projected = z @ coefficients[["PC1_coefficient", "PC2_coefficient"]].to_numpy()
            np.testing.assert_allclose(projected, original[["PC1", "PC2"]], atol=1e-12)


if __name__ == "__main__":
    unittest.main()
