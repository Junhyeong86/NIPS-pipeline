"""Membership, independent film means and sequence for the chapter's fixed search cohort."""
from pathlib import Path
from shutil import copyfile
import sys
import tempfile
import unittest

import pandas as pd


CHAPTER = Path(__file__).resolve().parents[1] / "thesis/chapters/membrane-sdl"
sys.path.insert(0, str(CHAPTER / "analysis"))
from chapter_cohort import search_films


class TestThesisSearchCohort(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.chapter = Path(self.tmp.name)
        self.trajectory = self.chapter / "analysis/original_endpoint_trajectories.csv"
        for name in ("analysis/original_endpoint_trajectories.csv", "review/sample_log.csv",
                     "review/chapter_punches.csv", "analysis/current/screening_actions.csv"):
            path = self.chapter / name
            path.parent.mkdir(exist_ok=True, parents=True)
            copyfile(CHAPTER / name, path)

    def test_archived_phases_and_film_counts(self):
        films = search_films(self.chapter)
        self.assertTrue(films.record_id.is_unique)
        self.assertEqual(films.groupby("chemistry").size().to_dict(),
                         {"PSf / PolarClean": 94, "Primospire / NMP": 60})

    def test_equal_size_replacement_with_a_validation_film_fails(self):
        films = pd.read_csv(self.trajectory)
        ledger = pd.read_csv(self.chapter / "review/sample_log.csv")
        validation = ledger.loc[ledger.phase.eq("Validation") & ledger.decision.eq("KEEP"), "record_id"].iloc[0]
        films.loc[0, "record_id"] = validation
        films.to_csv(self.trajectory, index=False)
        with self.assertRaisesRegex(ValueError, "trajectory IDs"):
            search_films(self.chapter)

    def test_changed_endpoint_fails_against_reviewed_positions(self):
        films = pd.read_csv(self.trajectory)
        films.loc[0, "E_bar"] += 1
        films.to_csv(self.trajectory, index=False)
        with self.assertRaises(AssertionError):
            search_films(self.chapter)


if __name__ == "__main__":
    unittest.main()
