"""SC-A6 C1 correction: compile specified exposure splits in exact decimal algebra."""
from .core import D
from . import c1


def exposure_parameters(variant,psi):
    p=D(psi);g=D('.02')
    if variant=='V0':return float(p),0.
    if variant=='V1':return float(p/2),float(p*g/2)
    if variant=='V2':return 0.,float(p*g)
    raise ValueError(variant)


def run():
    c1.exposure_parameters=exposure_parameters
    return c1.run()
