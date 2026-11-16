"""Focused mathematical/adapter checks beyond retained numerical reproduction."""
import unittest
from decimal import localcontext
from .core import *
from .stock import max_safe_horizon, stock_path, stock_allocation
from .c1 import exposure_parameters


class Numerics(unittest.TestCase):
    def test_joint_law_one_unit(self):
        for law in CFG['laws']:
            h=np.array([1e-4,.2,.99])
            p=a1.h_transform(h,(1,1,1),a1.share_path(law,3))
            self.assertTrue(np.allclose(p['lam'],-np.log1p(-h),rtol=1e-14,atol=1e-14))

    def test_aggregate_per_step_envelope(self):
        h=np.array([1e-9,1e-4,.01,.2])
        E=(10,11,100,1000)
        for law in CFG['laws']:
            u=a1.share_path(law,4)
            p=a1.h_transform(h,E,u)
            lower=(1-u)*h+np.array(E)*u*h
            upper=lower/(1-h)
            self.assertTrue(np.all(p['lam']>=lower*(1-1e-14)))
            self.assertTrue(np.all(p['lam']<=upper*(1+1e-14)))

    def test_terminal_common_independent_decimal_series(self):
        p=path(.7,1.5,.7,'perfect_common')
        lo,hi=terminal(p,law='perfect_common')
        # Sum ell(h0*exp(-beta*t)) by powers; no finite-tail truncation oracle.
        with localcontext() as ctx:
            ctx.prec=80
            beta=D('.7')*(D('.03')+D('.5')*D('.02'))
            total=sum(D('.0001')**k*(-beta*k).exp()/(k*(1-(-beta*k).exp())) for k in range(1,25))
        self.assertLessEqual(lo,float(total));self.assertGreaterEqual(hi,float(total))

    def test_pure_exponential_equality(self):
        p=path(.7,.5,.7,'independent')
        self.assertTrue(p['equality']);self.assertEqual(p['phase'],'divergent')
        self.assertEqual(terminal(p),(math.inf,math.inf))

    def test_destination_allocation_closure(self):
        b=path(.7,1.5,.7,'independent')
        i=path(.7,1.5,.7,'independent',s=0,duration=20,combined=True)
        a=allocations(b,i,'independent','destination')
        _,bb=endpoint(b,'destination');_,ii=endpoint(i,'destination')
        self.assertAlmostEqual(a['D_sym_lower']+a['X_sym_lower'],ii[0]-bb[0],places=13)
        self.assertEqual(endpoint(i,'destination')[0]-endpoint(b,'destination')[0],20)

    def test_same_danger_distinct_destination(self):
        b=path(.7,1,0,'perfect_common')
        i=path(.7,1,0,'perfect_common',s=0,duration=20)
        self.assertTrue(np.allclose(b['h'],i['h'],rtol=1e-14))
        self.assertEqual(compare(endpoint(b,'destination')[1],endpoint(i,'destination')[1])['sign'],'increase')
        p1=path(.7,1,0,'independent',g=.01)
        p3=path(.7,1,0,'independent',g=.03)
        self.assertEqual(compare(endpoint(p1,'destination')[1],endpoint(p3,'destination')[1])['sign'],'decrease')

    def test_overlapping_bounds_unresolved(self):
        self.assertEqual(compare((.1,.2),(.15,.25))['sign'],'unresolved')
        self.assertEqual(compare((.1,.2),(.1,.2))['sign'],'unresolved')
        self.assertEqual(compare((.1,.2),(.1,.2),True)['sign'],'null')

    def test_all_exposure_variant_baselines_equal(self):
        base=None
        for variant in ['V0','V1','V2']:
            psi,eta=exposure_parameters(variant,.7)
            p=path(.7,1.5,psi,'independent',eta=eta)
            if base is None:base=p
            else:self.assertEqual(base['E'],p['E']);self.assertTrue(np.array_equal(base['lam'],p['lam']))

    def test_guard_limit_before_cap(self):
        s=dict(M0=20,kappa=1.)
        T=max_safe_horizon(s)
        self.assertLess(T,2000)
        self.assertLess(math.ceil(20*math.exp(.02*T)),2**60)
        self.assertGreaterEqual(math.ceil(20*math.exp(.02*(T+1))),2**60)

    def test_graded_c2_exposure_earned_stock(self):
        s=dict(onset=100,quota=1,M0=20,kappa=.8)
        p=stock_path(1.5,'persistent',arms()[0],s,'graded')
        self.assertEqual(p['E'],tuple(int(x)+int(y) for x,y in zip(p['stock'].R_path,p['stock'].P_path)))
        self.assertGreater(max(p['E']),1)
        i=stock_path(1.5,'persistent',arms()[1],s,'graded')
        alloc=stock_allocation(p,i)
        self.assertAlmostEqual(alloc['D_sym']+alloc['X_sym'],i['cumulative'][-1]-p['cumulative'][-1],places=12)


if __name__=='__main__':unittest.main()
