"""Independent standard-library arithmetic on retained rows; no science imports."""
import csv,hashlib,json,math
from decimal import Decimal,localcontext,ROUND_CEILING
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];HERE=Path(__file__).resolve().parent
D=lambda x:Decimal(str(x))

def read(path):
    with (ROOT/path).open(newline='') as f:return list(csv.DictReader(f))
def js(path):return json.loads((ROOT/path).read_text())
def write(path,rows):
    if not rows:raise ValueError('empty derived table '+str(path))
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n',extrasaction='raise');w.writeheader()
        for r in rows:
            if set(r)!=set(rows[0]):raise ValueError('derived schema mismatch')
            w.writerow(r)
def near(x,y):
    a,b=float(x),float(y)
    return a==b or math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12)
def require(ok,message):
    if not ok:raise AssertionError(message)
def ell(h):return math.inf if h>=1 else -math.log1p(-h)
def joint(h,E,u):
    if E==0:return 0.
    if h==1:return math.inf
    c=(1-u)*h;p=u*h/(1-c)
    return ell(c)+float(E)*ell(p)
def direction(delta,x,y):
    tol=1e-12+1e-10*max(abs(float(x)),abs(float(y)))
    return 'numerical_zero' if abs(delta)<=tol else 'increase' if delta>0 else 'decrease'
def geometric(rate,T):
    """Exact geometric formula evaluated at 80 Decimal digits, amplitude h0=1e-4."""
    with localcontext() as ctx:
        ctx.prec=80;r=D(rate)
        if r<=0:raise ValueError('nondecaying account')
        return float(D('.0001')*(-r*(T+1)).exp()/(1-(-r).exp()))
def real_logistic(K,g,t):
    with localcontext() as ctx:
        ctx.prec=80
        return D(K)/(1+(D(K)/10-1)*(-D('.7')*D(g)*t).exp())
def logistic_count(K,g,t):
    x=real_logistic(K,g,t);return int(x.to_integral_value(rounding=ROUND_CEILING))
def cutoff(K,g):
    with localcontext() as ctx:
        ctx.prec=80
        crossing=(9*(D(K)/10-1)).ln()/(D('.7')*D(g))
        n=int(crossing.to_integral_value(rounding=ROUND_CEILING))
        require(real_logistic(K,g,n-1)<D('.9')*K<=real_logistic(K,g,n),'cutoff crossing')
        return str(crossing),n

def preserve():
    inventory=js('sc_a5/source_inventory.json')
    for row in inventory['protected']:require(hashlib.sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],'protected input '+row['path'])
    return len(inventory['protected'])

class Review:
    def __init__(self,out):self.out=out;self.claims=[];self.stats={}
    def claim(self,id,package,status,reason,source,placement='main-text central argument'):
        self.claims.append(dict(check_id=id,package=package,status=status,reason=reason,source_refs=source,placement=placement,endpoint='as specified in source_refs',units='dimensionless cumulative log-hazard / probability unless noted'))
