# From channel distance to a phase code

The educational source is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/),
Cambridge University Press, 2018. Section numbers and page numbers below follow the
author's [standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

## Where to start

- [§2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (p. 67) describes purifications.
  A reference can be retained when testing every logical input.
- [§3.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (p. 166) defines the completely
  bounded trace norm used for diamond error.
- [§4.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) (p. 219) introduces Schur
  channels, the entrywise multipliers in the converse.
- [§6.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) (p. 310) gives the separability
  criterion needed after complete dephasing.

## From the textbook to the experiment

The logical register has dimension $`K`$ and the physical space has $`2^n`$ basis strings.
The code must work even when a reference is entangled with the logical register. A phase
schedule multiplies each matrix entry $`|x\rangle\langle y|`$ by a phase difference.
Averaging schedules gives the Schur symbol $`G`$ of the [converse](../science/packing.md).
Complete dephasing corresponds to the identity matrix as a symbol, which destroys every
off-diagonal entry of the input. The project adds a uniform decoder based on a common
span and an explicit low-overlap family of schedules.

## Worked example

Take $`|01\rangle`$ and $`|10\rangle`$. Both have weight one, so the same phase on both
sites acts as a scalar. Put a cut after site one and choose phases $`\pi,0`$. The equal
superposition becomes the antisymmetric superposition. This maps one proposed code state
to an orthogonal state. A fixed total weight loses the prefix information that the [simultaneous construction](../science/phase-slips.md)
must control.

[Learning map](README.md) · [Full argument](../science/phase-slips.md) · [Earlier work](../references/README.md)
