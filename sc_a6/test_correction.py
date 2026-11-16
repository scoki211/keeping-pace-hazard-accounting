"""Regression checks for prescribed decimal equality and stable probability reporting."""
import math
import unittest
from decimal import Decimal,localcontext
from .core import path,profile_counts
from .c1_corrected import exposure_parameters
from .finalize import stable_difference


class Correction(unittest.TestCase):
    def test_prescribed_equalities_remain_exact(self):
        for total,theta in [(.35,0),(.7,.5)]:
            for variant in ['V0','V1','V2']:
                psi,eta=exposure_parameters(variant,total)
                p=path(.7,theta,psi,'independent',eta=eta,T=1000)
                self.assertTrue(p['equality'],(total,variant))
                self.assertEqual(p['phase'],'divergent')

    def test_all_variant_baseline_counts_through_delay_horizon(self):
        for total in [.35,.7]:
            target=profile_counts(.02,100,1,0,total,0.,5000)
            for variant in ['V1','V2']:
                psi,eta=exposure_parameters(variant,total)
                self.assertEqual(target,profile_counts(.02,100,1,0,psi,eta,5000))

    def test_stable_probability_difference_against_decimal(self):
        for lb,li in [(800.,600.),(50.,40.),(.1,.1+1e-15),(.1+1e-15,.1)]:
            with localcontext() as ctx:
                ctx.prec=100
                expected=float((-Decimal.from_float(lb)).exp()-(-Decimal.from_float(li)).exp())
            actual=stable_difference(lb,li)
            self.assertNotEqual(actual,0.)
            self.assertTrue(math.isclose(expected,actual,rel_tol=1e-13,abs_tol=0.),(expected,actual))

    def test_divergent_probability_identity(self):
        self.assertEqual(stable_difference(math.inf,math.inf),0.)
        self.assertEqual(stable_difference(0.,math.inf),1.)
        self.assertEqual(stable_difference(math.inf,0.),-1.)


if __name__=='__main__':unittest.main()
