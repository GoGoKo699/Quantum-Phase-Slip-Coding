# Quantum coding across hidden phase changes

The unknown parameters include both continuous phase values and discrete jump locations.
Pairwise comparison of nearby schedules explains the cost of a location, but the receiver
must correct every schedule with the same operations. This requires a simultaneous construction.

## Proof route

1. [A simultaneous code](phase-slips.md) — Count strings by walk displacements and use
   a partition of a frame to protect every allowed phase.
2. [A matching converse](packing.md) — Build a mixture of permitted phase schedules
   and compare it with complete dephasing.

## Scope

The result concerns a single block, fixed positive error and sublinear numbers of hidden
phase changes. It does not bound the computational complexity of finding the frame partition,
or the zero-error capacity.

[Worked example](../learning/bridge.md) · [Earlier work](../references/README.md) ·
[Finite checks](../verification/README.md) · [Overview](../README.md)
