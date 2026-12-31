# Quantum coding across hidden phase changes

**A phase can jump at any one of the gaps between transmitted qubits. How many qubits
must be spent protecting the message if the receiver never learns when the jumps occurred?**

Each unknown cut costs a full logarithm in redundancy. Each constant-phase stretch costs
another half logarithm. For $`n`$ labelled carriers, up to $`s=o(n)`$ changes and fixed
worst-case half-diamond error $`0\lt \epsilon\lt 1`$, the optimal logical dimension
$`K`$ obeys

```math
\begin{aligned}
n-\log_2 K
&=\frac{3s+1}{2}\log_2\frac{n}{s+1}\\
&\quad+O_\epsilon(s+1).
\end{aligned}
```

With no jumps the leading cost is half a logarithm. Allowing even one jump increases
it to two logarithms. Unlimited local processing is allowed. No pilot channel, preshared
entanglement or feedback is available.

## How the result works

Every phase schedule acts diagonally. A walk built from each computational string bounds
the number of phase patterns that must be handled simultaneously. Partitioning this
common space produces a coherent decoder that leaves nearly the same environmental state
for every logical label. For the converse, varying both the cut locations and the phases
creates many schedules with a bounded sum of overlaps.

## Reading routes

- [Scientific overview](science/README.md) and [principal result](science/phase-slips.md)
- [A matching converse](science/packing.md)
- [Learning map](learning/README.md) and [worked example](learning/bridge.md)
- [Earlier work](references/README.md) and [bibliography](references/bibliography.md)
- [Question index](llms.txt)

## Reproduce the checks

Use Python 3.11 through 3.13 with the pinned NumPy release, or an existing compatible NumPy installation.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script enumerates nine-qubit strings, tests the overlap formula and evaluates a
finite polar decoder. See the [verification guide](verification/README.md) for the expected
results and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
