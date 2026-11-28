import unittest
import verify


class TestAv34214312CycleType(unittest.TestCase):
    def test_avoidance_fast_matches_bruteforce(self):
        import itertools
        for n in range(1, 7):
            for p in itertools.permutations(range(n)):
                self.assertEqual(
                    verify.avoids_3421_4312(p),
                    verify.avoids_3421_4312_bruteforce(p),
                )

    def test_symmetry_closure(self):
        verify.verify_lemma1_symmetries()

    def test_stitching_lemma(self):
        verify.verify_lemma2_stitching()

    def test_marked_invariance_av312_3421(self):
        verify.verify_lemma3_av312(max_n=8)

    def test_exhaustive_small_n_and_shift_bound(self):
        verify.verify_lemma4_and_5_and_main(max_n=7)

    def test_diamond_counterexample_outside_class(self):
        # 3421 and 4312 (1 cycle) vs 4231 (3 cycles) all share G = K_4 - e
        p3421 = (2, 3, 1, 0)
        p4312 = (3, 2, 0, 1)
        p4231 = (3, 1, 2, 0)
        self.assertFalse(verify.avoids_3421_4312(p3421))
        self.assertFalse(verify.avoids_3421_4312(p4312))
        self.assertTrue(verify.avoids_3421_4312(p4231))
        self.assertTrue(verify.are_isomorphic(verify.inv_graph_adj(p3421), verify.inv_graph_adj(p4231)))
        self.assertEqual(verify.cycle_type(p3421), (4,))
        self.assertEqual(verify.cycle_type(p4231), (2, 1, 1))


if __name__ == "__main__":
    unittest.main()
