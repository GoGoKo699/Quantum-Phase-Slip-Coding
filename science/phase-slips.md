# Redundancy for an unknown phase schedule

A transmitter and receiver use $`n`$ labelled qubits once. The channel rotates each
qubit by $`\mathrm{diag}(1,e^{i\theta_t})`$. The phase is constant on stretches and
has at most $`s`$ changes between adjacent slots. The values, locations and number of
changes are all hidden. One encoder and decoder must work uniformly for this family.
They may use arbitrary local quantum operations and local ancillas. There is no auxiliary
channel, preshared entanglement, common random seed or feedback.

Let $`K`$ be the largest logical dimension with worst-case half-diamond distance at
most $`\epsilon`$ from the identity. For any fixed $`0\lt \epsilon\lt 1`$ and $`0\le s=o(n)`$,
writing $`r=s+1`$, the redundancy in qubits is

```math
n-\log_2 K
=\left(s+\frac{r}{2}\right)\log_2\frac{n}{r}
+O_\epsilon(r).
```

Rounding to whole logical qubits costs less than one additional qubit. A single unknown
phase costs half a logarithm. One unknown change between two phases costs two logarithms.
The [converse](packing.md) shows why a cut costs a full logarithm in addition to the
two half-logarithms for its adjacent phases.

## A simultaneous count for all cuts

Every allowed sequence can be divided into exactly $`r`$ nonempty consecutive intervals,
since adjacent intervals may share their phase. For a computational string $`x`$, an
interval $`I`$ contributes to the phase through its Hamming weight. The centered count
$`z_I=\sum_{t\in I}(2x_t-1)`$ contains the same information for fixed $`I`$.

Draw $`x`$ uniformly and let $`S_t`$ be its walk of centered counts. With $`h=\lceil\sqrt{n/r}\rceil`$,
mark time zero and then each first displacement of magnitude $`h`$ from the last mark.
Let $`H`$ count the completed displacements by time $`n`$. The expected sum of the squares
of the completed displacements and the final unfinished displacement equals $`n`$. This
follows by tracking the square since the last mark. Each new bit adds one in conditional
expectation and marking transfers the square to the accumulated total. Hence $`\mathbb E H\le n/h^2\le r`$.
Keep the set $`G`$ of strings with $`H\le 2r`$, of size $`N\ge2^{n-1}`$.

Between any two times the walk displacement is bounded by $`h`$ times the number of
marks in between, counting the right endpoint, plus $`2h`$ for the two endpoint remainders.
On $`G`$, simultaneously for every partition,

```math
\sum_I |z_I|\le 4rh.
```

For any fixed cut pattern, there are at most $`2^r\binom{4rh+r}{r}\le (C\sqrt{n/r})^r`$
vectors of interval counts, by assigning signs and distributing the absolute counts.
Within each class the channel acts by a scalar. Thus its diagonal vector restricted
to $`G`$ lies in the span of the class indicators for that cut pattern. Summing the
dimensions over patterns bounds the common span dimension $`D`$ by

```math
D\le\binom{n-1}{s}(C\sqrt{n/r})^r
\le C_1^r(n/r)^{s+r/2}.
```

Here $`\binom{n-1}{s}=1`$ at $`s=0`$. The span contains the all-ones vector. A simultaneous
count is essential. Selecting a charge sector separately after the cuts would give the
decoder information it does not receive.

## A code for any span of diagonal unitaries

Suppose on $`N`$ coordinates a family of unit-modulus diagonal vectors, including the
identity, spans a space of dimension $`D`$. There is one code of dimension at least
$`c_\epsilon N/D`$ with uniform half-diamond error at most $`\epsilon`$. This statement
is existential and does not bound compilation cost.

Use an $`N`$-by-$`D`$ isometry $`V`$ onto the span. Write the conjugate row vectors
as $`v_x`$, so $`\sum_x v_x v_x^*=I`$. Every allowed vector divided by $`\sqrt N`$ has
the form $`Vc`$ for a unit vector $`c`$. In particular, all its entries have squared
modulus $`1/N`$.

Fix $`0\lt \delta\le1/10`$ with $`6\delta\le\epsilon^2`$. Remove rows with $`\|v_x\|^2\gt D/(\delta^2 N)=b`$.
At most $`\delta^2 N`$ rows are removed. Complete the remaining frame to the identity
with fictitious rows of squared norm at most $`b`$, by splitting each eigenvalue of
its positive deficit. Let $`m=\lfloor\delta^4 N/D\rfloor`$. If $`m\lt 2`$, one logical
dimension suffices for the claimed constant bound. Otherwise use [the frame partition theorem](../references/related-work.md)
to divide the completed frame into $`m`$ parts with each frame sum bounded above by

```math
(1/\sqrt m+\sqrt b)^2 I\le (1+\delta)^2 I/m.
```

Throw away the fictitious rows. For a remaining bin $`B`$, write $`V_B`$ for the restriction
of $`V`$ to its rows and $`p_B=|B|/N`$. Then $`\|V_Bc\|^2=p_B`$ for every allowed vector.
All $`p_B`$ are at most $`(1+\delta)^2/m`$, and they sum to at least $`1-\delta^2`$.
A constant fraction of bins satisfy $`p_B\ge(1-\delta)/m`$. Indeed their fraction is
at least $`(\delta-\delta^2)/(3\delta+\delta^2)`$.

Encode a logical basis label as the uniform superposition on its retained bin. Decode
coherently by copying the bin label to a logical register and applying the inverse polar
isometry of $`V_B`$ on its image. This partial isometry can be extended on each bin
by enlarging a discarded register. For a fixed allowed phase the resulting environment
vector for that label is

```math
e_B=(V_B^*V_B/p_B)^{1/2}c .
```

It has unit norm, and $`T_B=V_B^*V_B/p_B`$ has operator norm at most $`(1+\delta)^2/(1-\delta)`$.
Since $`\sqrt{T_B}\ge T_B/\sqrt{\|T_B\|}`$, its overlap with $`c`$ is at least $`\sqrt{1-\delta}/(1+\delta)`$.
Thus $`\|e_B-c\|^2\le 6\delta`$. Orthogonality of the logical labels gives the same
norm bound on the difference of the full isometries even after adjoining a reference.
Tracing out the environment gives the half-diamond guarantee.

The count on $`G`$ now proves the upper bound on redundancy. The decoder never estimates
the cut locations or the phases. It leaves information about them in a register that
is nearly independent of the logical label.

[Matching packing bound](packing.md) · [Context](../references/related-work.md) · [Checks](../verification/check.py)
