"""Small arithmetic/interval fixtures only; no retained runners or new paths."""
import math
import pytest
from .common import joint,ell,cutoff,real_logistic,D
from .magnitudes import magnitude

def test_homogeneous_H_support_and_multiplicity():
    h=.01
    assert joint(h,0,.5)==0
    assert joint(h,7,0)==ell(h)
    assert joint(h,7,1)==7*ell(h)
    c=.5*h;p=.5*h/(1-c)
    assert math.isclose(joint(h,7,.5),-math.log((1-c)*(1-p)**7),abs_tol=1e-15)

def test_cutoff_is_real_crossing_not_rounded_count_threshold():
    crossing,n=cutoff(100,'.03')
    assert n==210
    assert real_logistic(100,'.03',n-1)<D(90)<=real_logistic(100,'.03',n)
    assert float(crossing)<n

def test_hazard_change_does_not_equal_probability_change():
    row=magnitude('fixture','synthetic',(math.log(2),)*2,(math.log(4),)*2,'finite','B','I',1,1)
    assert math.isclose(row['relative_hazard_change_lower'],1)
    assert math.isclose(row['relative_probability_change_lower'],.5)

def test_terminal_ratio_bounds_use_denominator_in_opposite_order():
    r=magnitude('fixture','synthetic',(1,2),(3,5),'terminal','B','I','infinity','infinity')
    assert (r['delta_Lambda_lower'],r['delta_Lambda_upper'])==(1,4)
    assert (r['relative_hazard_change_lower'],r['relative_hazard_change_upper'])==(.5,4)

@pytest.mark.parametrize('baseline',[0,math.inf])
def test_no_relative_hazard_against_zero_or_infinite_baseline(baseline):
    r=magnitude('fixture','synthetic',(baseline,)*2,(1,)*2,'terminal','B','I',0,0)
    assert r['relative_hazard_change_lower']==r['relative_hazard_change_upper']==''
