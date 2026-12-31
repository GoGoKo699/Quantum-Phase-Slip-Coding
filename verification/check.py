"""Finite checks of packing, typical counts and coherent bin decoding. Requires NumPy."""
import itertools
import numpy as np

n = 9
bits = np.array(list(itertools.product([0, 1],repeat=n)))
N = len(bits)
angles = np.array([([a]*t+[b]*(n-t)) for a,b,t in itertools.product(
    (0,.45), (np.pi, np.pi+.45), (4,5,6))])
u = np.exp(1j * bits @ angles.T)/np.sqrt(N)
g = u.conj().T @ u
np.testing.assert_allclose(abs(g),
    abs(np.cos((angles[:,None]-angles[None,:])/2)).prod(axis=-1), atol=1e-12)
assert np.linalg.eigvalsh(g).max() <= np.max(abs(g).sum(axis=1)) + 1e-12

# Make the common span directly, without grouping by a known cut during decoding.
classes = []
h = int(np.ceil(np.sqrt(n/2)))
for t in range(1,n):
    k = bits[:,:t].sum(axis=1)
    l = bits[:,t:].sum(axis=1)
    classes.extend([(k==a)&(l==b) for a in range(t+1) for b in range(n-t+1)])
    assert np.max(abs(2*k-t)+abs(2*l-(n-t))) <= 8*h
basis,sv,_ = np.linalg.svd(np.array(classes, float).T, full_matrices=False)
V = basis[:,sv>1e-10]
c = V.T @ u
np.testing.assert_allclose(V @ c,u,atol=1e-12)
# A finite diagnostic partition. The theorem uses existence from the frame inequality.
bins = np.array_split(np.random.default_rng(21).permutation(N),2)
for B in bins:
    p = len(B)/N
    restricted = V[B]/np.sqrt(p)
    U,s,W = np.linalg.svd(restricted, full_matrices=False)
    env = (U @ W).T @ u[B]/np.sqrt(p)
    np.testing.assert_allclose(np.linalg.norm(env,axis=0),1,atol=1e-12)
    overlap = np.sum(c.conj()*env,axis=0)
    assert np.min(overlap.real) >= 1/s.max()-1e-12
    print("bin size",len(B),"minimum overlap",round(np.min(overlap.real),6))
# A wrong shortcut keeps just one total-weight sector. The cut can still add a relative sign.
one_excitation = bits[bits.sum(axis=1)==1]
pair = one_excitation[[0,-1]]
assert np.all(pair.sum(axis=1)==1)
assert abs(np.exp(1j*pair[:,0]*np.pi).mean()) < 1e-12
print("total-weight-only code loses coherence under a hidden cut")
