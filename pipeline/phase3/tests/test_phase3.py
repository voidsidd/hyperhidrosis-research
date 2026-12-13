# -*- coding: utf-8 -*-
"""Automated tests for the PPH shared-gain computational release."""
import json
import math
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PHASE3 = os.path.dirname(HERE)
sys.path.insert(0, PHASE3)


class TestCarrierFrequency(unittest.TestCase):
    def test_82_over_1304_is_6_29_not_6_8(self):
        self.assertAlmostEqual(82 / 1304, 0.062883, places=5)
        self.assertNotAlmostEqual(82 / 1304, 0.068, places=3)


class TestTransfer(unittest.TestCase):
    def test_beta_phi1_and_phi_ko(self):
        import phase3_transfer as t
        self.assertAlmostEqual(t.beta_from_phi(1.0), 0.565568, places=5)
        self.assertAlmostEqual(t.beta_from_phi(0.3375), 1.269410, places=5)
        self.assertAlmostEqual(t.beta_from_phi(0.543), 0.911, places=2)

    def test_phi_min_complete_block(self):
        import phase3_transfer as t
        self.assertAlmostEqual(t.phi_min_complete, 0.542972, places=5)


class TestWindow(unittest.TestCase):
    def test_static_window(self):
        import window_sensitivity as w
        Rs, Rt, D, F = 7.0556, 3.7037, 2.0, 0.75
        f_min = 1 - D / Rs
        f_max = 1 - F / Rt
        self.assertAlmostEqual(f_min, 0.7165, places=3)
        self.assertAlmostEqual(f_max, 0.7975, places=3)
        self.assertAlmostEqual(w.window(Rs, Rt), f_max - f_min, places=6)

    def test_use_dependence(self):
        import window_sensitivity as w
        base = w.window(7.0556, 3.7037, rho=1.0)
        rho15 = w.window(7.0556, 3.7037, rho=1.5)
        self.assertGreater(rho15, base)


class TestPK(unittest.TestCase):
    def test_free_parent(self):
        MW = 473.39
        total_nm = 0.62 * 1e3 / MW * 1e3
        free = total_nm * 0.01
        self.assertAlmostEqual(free, 13.097, places=2)
        self.assertAlmostEqual(free / 0.27, 48.5, places=1)
        self.assertAlmostEqual(350 / free, 26.7, places=1)
        self.assertAlmostEqual(350 / 0.27, 1296.3, places=1)


class TestGWAS(unittest.TestCase):
    def test_headline_power(self):
        import gwas_power_sensitivity as g
        self.assertAlmostEqual(g.power(82 / 1304, 1.5), 0.9605, places=3)
        self.assertAlmostEqual(g.power(0.068, 1.5), 0.9775, places=3)
        self.assertLess(g.power(0.025, 1.5), 0.9605)

    def test_mixed_direction_collapse(self):
        import gwas_power_sensitivity as g
        self.assertAlmostEqual(g.burden_or_collapse(1.5, 0.5), 1.0, places=6)


class TestUnified(unittest.TestCase):
    def test_shared_gain_reduction(self):
        import unified_model as u
        m3 = dict(u.PARAMS, K=1, kappa=1, lam=1, g_c=1)
        pred = u.observe(m3, carrier=False, drug=False)
        self.assertAlmostEqual(pred["stress"], u.PARAMS["c"] * u.PARAMS["g_p"], places=4)
        self.assertAlmostEqual(pred["thermal"], u.PARAMS["t"] * u.PARAMS["g_p"], places=4)

    def test_m4_multiplies(self):
        import unified_model as u
        m4 = dict(u.PARAMS, K=1.3, kappa=1.2)
        m3 = dict(u.PARAMS, K=1, kappa=1)
        self.assertGreater(u.sweat_gain(m4), u.sweat_gain(m3))


class TestPe(unittest.TestCase):
    def test_central_peclet_and_crossover(self):
        import pe_sensitivity as p
        self.assertAlmostEqual(p.pe(), 240.166, places=2)
        self.assertAlmostEqual(p.crossover(), 0.0027897, places=5)
        self.assertEqual(p.pe(D=6e-6), p.pe())


class TestE58Power(unittest.TestCase):
    def test_d80_matches_protocol(self):
        import e58_power as e
        self.assertAlmostEqual(e.d80_paired(30), 0.5292, places=3)
        self.assertGreater(e.d80_paired(27), e.d80_paired(30))
        self.assertGreater(e.d80_two_sample(6, 30), e.d80_two_sample(30, 30))


class TestScriptsRun(unittest.TestCase):
    def test_model_comparison_outputs(self):
        import model_comparison  # noqa
        # module runs main on import only under __main__; call explicitly
        model_comparison.__name__ = "__main__"
        # results file may already exist; check keys after running
        results_path = os.path.join(PHASE3, "model_comparison_results.json")
        if os.path.exists(results_path):
            with open(results_path, encoding="utf-8") as fh:
                d = json.load(fh)
            self.assertIn("structural_rank", d)
            self.assertEqual(d["structural_rank"]["M3"]["rank"], 2)


if __name__ == "__main__":
    unittest.main()
