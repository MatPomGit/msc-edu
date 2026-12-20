import random
import unittest

from scripts.simulate_edu_model import SCENARIOS, choose, experiment, fit_half_life, run


class EducationSimulationTests(unittest.TestCase):
    def test_feasibility_and_ties(self):
        means = {"A": (40, 30), "B": (60, 60)}
        costs = {"A": 2, "B": 3}
        self.assertIsNone(choose(means, costs, 1, 0.5))
        self.assertEqual(choose(means, costs, 2, 0.5), "A")
        self.assertEqual(choose(means, costs, 3, 0.5), "B")
        self.assertIsNone(choose({"A": (1, 1), "B": (1, 1)}, costs, 3, 0.5))
        self.assertIsNone(choose({"A": None, "B": (1, 1)}, costs, 3, 0.5))

    def test_tied_reference_is_feasible_but_has_no_unique_answer(self):
        tied = {"A": (60, 70, 50, 2), "B": (65, 50, 70, 2)}
        result = experiment(random.Random(4), tied, 20, 40, 0.0, 0.5, 2)
        self.assertTrue(result["wykonalne"])
        self.assertIsNone(result["oracle"])
        self.assertEqual(result["powod"], "remis_wzorca")

    def test_choose_only_checks_ties_at_the_top(self):
        costs = dict.fromkeys(("A", "B", "C"), 1)
        self.assertEqual(choose({"A": (1, 1), "B": (1, 1), "C": (2, 2)},
                                costs, 1, 0.5), "C")
        self.assertIsNone(choose({"A": (1, 1), "B": (2, 2), "C": (2, 2)},
                                 costs, 1, 0.5))

    def test_weights_change_tradeoff_decision(self):
        means = {"A": (75, 40), "B": (55, 70)}
        self.assertEqual(choose(means, {"A": 2, "B": 3}, 3, 0.75), "A")
        self.assertEqual(choose(means, {"A": 2, "B": 3}, 3, 0.25), "B")

    def test_missing_values_are_deferred(self):
        result = experiment(random.Random(4), SCENARIOS["rozbieznosc"], 20, 40, 1.0, 0.5, 3)
        self.assertEqual(result["odroczenia"], 20)
        self.assertIsNone(result["blad_wyboru_wsrod_rozstrzygnietych"])

    def test_grid_recovers_expected_half_life_with_exact_counts(self):
        counts = [round(10000 * 0.8 * 2 ** (-t / 7)) for t in (2, 7, 14)]
        self.assertAlmostEqual(fit_half_life(counts, 10000), 7.0, delta=0.1)

    def test_results_are_reproducible(self):
        self.assertEqual(run(12, 12, 3), run(12, 12, 3))


if __name__ == "__main__":
    unittest.main()
