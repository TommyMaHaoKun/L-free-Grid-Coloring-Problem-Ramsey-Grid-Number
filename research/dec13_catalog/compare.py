"""Match streamed representatives to the compressed catalog up to geometry."""
import sys
from patch import catalog, orbits

if not __debug__:
    raise RuntimeError("Use Python without -O")
expected = set(catalog())
counts = {}
with open(sys.argv[1],encoding="ascii") as f:
    for line in f:
        n,r,s = line.split()
        assert n=="13"
        orbit = next(orbits([s],13))
        assert len(orbit)==6 and orbit<=expected
        expected.difference_update(orbit)
        counts[int(r)] = counts.get(int(r),0)+1
assert not expected and counts=={11:21,12:467,13:3748}
print("PASS",counts)
