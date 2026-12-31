# Why the cut locations cost a full logarithm each

We prove the converse for [the phase schedule model](phase-slips.md). A universal code
must succeed on any probability mixture of allowed schedules. We use schedules separated
in both phase and time. All constants below are absolute for $`L=\lfloor n/r\rfloor`$
sufficiently large.

## Build a large low-overlap family

Divide the first $`rL`$ slots into $`r`$ equal cells. Extend the last cell to the end.
Each boundary initially at $`iL`$ may move to $`iL+t_i`$, where $`t_i`$ ranges from
zero to $`\lfloor L/4\rfloor`$. Each interval independently selects its phase from a
grid with spacing $`1/\sqrt L`$ in $`[0,\pi/4]`$ for odd intervals and $`[\pi,5\pi/4]`$
for even intervals. The number of schedules satisfies $`M\ge c^r L^{s+r/2}`$.

Write $`u_\alpha`$ for the unit vector of diagonal entries of schedule $`\alpha`$, normalized
by $`2^{-n/2}`$. The absolute overlap of two such vectors is

```math
|\langle u_\alpha,u_{\alpha'}\rangle|
=\prod_{t=1}^n\left|\cos\frac{\theta_t-\theta'_t}{2}\right|.
```

At least $`L/2`$ sites of every cell always belong to the same indexed interval in both
schedules. Their factor is at most $`\exp(-c_0(k_i-k'_i)^2)`$ for the two integer grid
labels. At each displaced boundary $`|t_i-t'_i|`$ sites belong to intervals of opposite
parity. Each of these contributes at most $`\sin(\pi/8)\lt 1`$. The two sets of charged
sites are disjoint. Summing absolute overlaps over the second schedule multiplies convergent
Gaussian and geometric sums. The Gram operator norm is at most its largest absolute
row sum, hence at most $`C^r`$.

## Convert overlap into a universal converse

Let $`\mathcal N`$ be the uniform mixture over the schedules and let $`\Delta`$ fully
dephase in the computational basis. The Schur symbol of $`\mathcal N`$ is

```math
G=\frac{2^n}{M}\sum_\alpha u_\alpha u_\alpha^*
\le \frac{2^n C^r}{M}I .
```

The bound follows from equality of the nonzero spectra of the two Gram products. A positive
semidefinite Schur symbol gives a completely positive map, so $`2^n C^r\Delta/M-\mathcal N`$
is completely positive. This uses the signed complex Gram matrix. Taking coordinatewise
absolute values before bounding the symbol could discard the separation between cut
locations.

Insert any encoder and decoder and test on half of a maximally entangled state of logical
dimension $`K`$. The dephasing channel is entanglement breaking and the final separable
state has target overlap at most $`1/K`$. The uniform error guarantee gives overlap
at least $`1-\epsilon`$ for the mixture. Complete positivity yields

```math
1-\epsilon\le \frac{2^n C^r}{MK}.
```

Taking logarithms proves the converse, since replacing $`L`$ by $`n/r`$ changes the
expression by at most $`O(r)`$. The argument gives no converse with side information
on the cut locations or an independent noiseless transmission link.

[Construction](phase-slips.md) · [Earlier work](../references/related-work.md)
