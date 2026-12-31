# Learning map

Twelve background milestones combine quantum codes, diagonal noise and finite-dimensional
frames. Eighteen further milestones follow the construction and the converse until their
logarithmic costs match.

The [textbook bridge](bridge.md) identifies the relevant sections of Watrous and works
through an example. Each entry names its earlier dependencies and the part of the proof
it helps explain.

## Background and preliminaries

### M01 · What is sent through the channel?

Identify a binary string as one basis label for the physical register and separate it
from a logical message.

Prerequisites — None · [Textbook bridge](bridge.md)

### M02 · Why can a global phase be ignored?

Compare a phase on a single amplitude with the relative phase between two strings.

Prerequisites — M01 · [Textbook bridge](bridge.md)

### M03 · When is total weight sufficient?

Explain why a common rotation acts identically on all strings of equal Hamming weight.

Prerequisites — M02 · [A simultaneous code](../science/phase-slips.md)

### M04 · How can one phase cut defeat that code?

Use two strings of the same weight to expose the role of the prefix count.

Prerequisites — M03 · [Textbook bridge](bridge.md)

### M05 · What may the receiver learn?

Identify which parameters stay hidden and why one decoder must handle the whole family.

Prerequisites — M04 · [A simultaneous code](../science/phase-slips.md)

### M06 · What does a reference system test?

Describe how entanglement with a reference can expose loss of coherence in superpositions.

Prerequisites — M01, M02 · [Textbook bridge](bridge.md)

### M07 · Why measure half-diamond error?

Connect a uniform channel-distance bound to every purified input and to the maximally entangled test.

Prerequisites — M06 · [Textbook bridge](bridge.md)

### M08 · How can a random phase mixture be written?

Average products of diagonal entries to obtain an entrywise multiplier on matrix elements.

Prerequisites — M02 · [Textbook bridge](bridge.md)

### M09 · Which multiplier erases all quantum correlations with a reference?

Recognize the identity matrix as the symbol of complete dephasing and explain separability of its output.

Prerequisites — M06, M08 · [Textbook bridge](bridge.md)

### M10 · What is an analysis frame?

Read rows of an isometry as vectors whose outer products sum to the identity.

Prerequisites — M01 · [A simultaneous code](../science/phase-slips.md)

### M11 · How does a polar decomposition preserve vectors?

Factor a restricted isometry into a positive part and a partial isometry on its image.

Prerequisites — M10 · [A simultaneous code](../science/phase-slips.md)

### M12 · What would a simultaneous correction accomplish?

Combine the hidden schedule, arbitrary reference and frame perspective into a requirement
for a common environment vector.

Prerequisites — M05, M07, M11 · [A simultaneous code](../science/phase-slips.md)

## Narrative and innovation

### M13 · How does a string define a walk?

Center its bits as unit steps and read an interval weight from the net displacement.

Prerequisites — M03 · [A simultaneous code](../science/phase-slips.md)

### M14 · Why mark displacements of a chosen size?

Use the accumulated square of completed steps and the unfinished square to bound the
expected number of marks.

Prerequisites — M13 · [A simultaneous code](../science/phase-slips.md)

### M15 · How can the same strings work for every partition?

Charge each interval its internal marks and two endpoint remainders, then sum the bounds.

Prerequisites — M14 · [A simultaneous code](../science/phase-slips.md)

### M16 · How many count vectors survive?

Distribute the available absolute displacement and signs among the intervals to bound
the number of classes.

Prerequisites — M15 · [A simultaneous code](../science/phase-slips.md)

### M17 · How large is the joint phase span?

Add the class counts over all cut patterns while keeping the coordinates on one common set.

Prerequisites — M05, M16 · [A simultaneous code](../science/phase-slips.md)

### M18 · Why discard high-norm frame rows?

Limit the leverage of a single coordinate without discarding a large fraction of the available strings.

Prerequisites — M10, M17 · [A simultaneous code](../science/phase-slips.md)

### M19 · How can a theorem for complete frames apply?

Complete the positive deficit with fictitious rows and remove them after partitioning.

Prerequisites — M18 · [A simultaneous code](../science/phase-slips.md)

### M20 · What does the partition inequality guarantee?

Distinguish an upper operator bound from a two-sided approximation on every vector.

Prerequisites — M19 · [Earlier work](../references/related-work.md)

### M21 · Why do many bins have enough strings?

Combine flat phase amplitudes, the operator bound and the surviving total mass.

Prerequisites — M20 · [A simultaneous code](../science/phase-slips.md)

### M22 · What is the logical basis?

Represent each retained label by a uniform coherent superposition inside its own bin.

Prerequisites — M21 · [A simultaneous code](../science/phase-slips.md)

### M23 · How does the decoder avoid measuring the message?

Copy the bin label coherently and apply the inverse polar isometry to the data within each bin.

Prerequisites — M11, M22 · [A simultaneous code](../science/phase-slips.md)

### M24 · Why is one side of the frame bound enough?

Use the exact norm of the physical phase vector in each bin to force high overlap with
the desired environment.

Prerequisites — M12, M23 · [A simultaneous code](../science/phase-slips.md)

### M25 · How does overlap imply an achievable rate?

Extend the isometry estimate to a reference and combine the retained bin count with the span estimate.

Prerequisites — M07, M17, M24 · [A simultaneous code](../science/phase-slips.md)

### M26 · Why alternate two arcs of phase values?

Separate adjacent intervals so a moved boundary creates many mismatched sites.

Prerequisites — M04, M05 · [A matching converse](../science/packing.md)

### M27 · How many schedules can the converse use?

Vary each boundary over a time window and each phase over a grid with inverse-square-root spacing.

Prerequisites — M26 · [A matching converse](../science/packing.md)

### M28 · Why do overlaps have bounded row sums?

Combine a geometric loss for time displacement and a Gaussian loss for phase displacement
on disjoint sites.

Prerequisites — M08, M27 · [A matching converse](../science/packing.md)

### M29 · What does the Gram bound imply for every code?

Compare the mixture to complete dephasing in completely positive order, then test maximal entanglement.

Prerequisites — M07, M09, M28 · [A matching converse](../science/packing.md)

### M30 · Where does each part of the redundancy come from?

Match the two counting arguments and interpret the separate costs of continuous phases
and hidden times within the stated regime.

Prerequisites — M25, M29 · [A matching converse](../science/packing.md)

[Proof route](../science/README.md) · [Main page](../README.md)
