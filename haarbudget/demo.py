from .advanced_demo import (
    band_quotas,
    optimize_tree_bundles,
    reconstruct_region,
    prune_disjoint_payload,
)
from math import isclose
from .average import global_average
from .band_energy import band_energy
from .certificate import verify
from .compress import compress
from .energy import energy as norm
from .forward import transform as forward
from .inverse import invert
from .mse import error
from .per_band import slots
from .progressive import progressive as sequence
from .quota import budget_for
from .rate import payload_items
from .rectangular import transpose
from .repetition import constant
from .signals import alternating
from .update_check import update_check

X=((2,3,6,6),(1,3,1,2))

def transform():
    assert error(X,invert(forward(X)))<1e-25
    assert error(transpose(X),invert(forward(transpose(X))))<1e-25
    return '2×4 and 4×2'

def budget():
    p=compress(constant((2,4),3),1)
    assert isclose(global_average(p),3) and slots(p)=={(0,'DC'):1}
    return payload_items(p)

def energy():
    p=compress(X,3)
    assert verify(X,p) and isclose(norm(X),sum(band_energy(forward(X)).values()))
    return p.dropped_energy

def progressive():
    p=budget_for(sequence(X,[0,2,4,8]),1e-10)
    assert len(p.coefficients)==8 and verify(X,p)
    return p.shape

def signals():
    bx=band_energy(forward(alternating((2,8),1)))
    by=band_energy(forward(alternating((2,8),0)))
    assert isclose(bx[1,'H'],16) and isclose(by[1,'V'],16)
    return (bx[1,'H'],by[1,'V'])

def updates():
    y=((4,3,6,6),X[1])
    ok,edits=update_check(compress(X,4),compress(y,4))
    assert ok and edits>0
    return edits


WORKFLOWS = {
    'band_quotas': band_quotas,
    'optimize_tree_bundles': optimize_tree_bundles,
    'reconstruct_region': reconstruct_region,
    'prune_disjoint_payload': prune_disjoint_payload,

    'transform': transform,
    'budget': budget,
    'energy': energy,
    'progressive': progressive,
    'signals': signals,
    'updates': updates,
}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workflow', choices=tuple(WORKFLOWS) + ('all',))
    args = parser.parse_args()
    selected = WORKFLOWS if args.workflow == 'all' else (args.workflow,)
    for name in selected:
        WORKFLOWS[name]()
        print(f'OK {name}')


if __name__ == '__main__':
    main()
