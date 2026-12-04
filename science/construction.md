# One-arm fanout and parity decoding

The optimal critical-regime readout can be implemented with a balanced beam splitter, vacuum inputs, a splitter tree, and threshold detectors.

1. Interfere the two input paths on a balanced splitter, with the chosen optical phase such that one output arm has positive branch overlap and one has negative overlap.
2. Split the positive arm equally into m = M−1 modes. Send the negative arm directly to the last detector. The split can use a binary tree with the intensity ratios given by the descendant leaf counts.
3. On each shot count D, the number of clicks on the split arm. Report the plus sign when N−D is even and the minus sign when N−D is odd. The last detector can be ignored by this decoder.

This uses M−1 beam splitters including the first mixer, M−2 vacuum inputs, and optical depth at most one plus the ceiling of log₂(M−1). Every input shot produces a sign. The parity may be computed as the XOR of the measured bits and the supplied parity of N.

## Exact finite-size contrast

Define decoder contrast as half the difference between its mean signed answers under the two hypotheses. In the probability model p of the [cross term](model.md), each photon label is in the split arm with probability one half and is uniform on its m ports there. Let K be the number of positive-arm labels and D their number of occupied ports. The signed-amplitude factor contributing to contrast is (−1) raised to N−K. Multiplying it by the decoder score leaves (−1) raised to K−D. A repeat in that arm flips the signal. Repeats in the unsplit arm do not change this residual phase.

Let a_n(d) be the signed probability weight of d occupied positive ports after n draws, using the sign (−1) raised to the repeat count. Start with a_0(0)=1, and set out-of-range weights to zero. A draw to the negative arm gives a same-occupancy contribution of one half. A repeated positive label subtracts d/(2m) from that same coefficient. A new positive label adds a weight to the next occupancy.

```math
a_{n+1}(d)=\frac{1-d/m}{2}\,a_n(d)+
\frac{1-(d-1)/m}{2}\,a_n(d-1).
```

All weights are nonnegative. The receiver's contrast is the sum of the final weights. Its decision is exactly the equal-prior likelihood rule when only the split-arm pattern is retained, because by permutation symmetry every specific pattern of size d has signed mass of sign (−1) raised to N−d. The optional unsplit-arm bit can change the total variation by at most twice the probability 2 raised to −N, since its no-click event requires every label to choose the split arm.

## Critical limit

At M/N² approaching a positive constant α, the number of positive-arm equal pairs converges to a Poisson law of mean 1/(8α). One pair lands in the same positive port with probability 1/(4m). Intersecting equal-pair events have joint probability 1/(8m²), and disjoint pairs are independent. Therefore the dependency-graph Poisson error is O(N³/m²), and a positive port gets three or more labels with probability of that same order. On the event of no triples the equal-pair count equals K−D. Its parity expectation tends to exp(−1/(4α)). The [arbitrary-interferometer converse](critical-window.md) gives the same limit.

By comparison, splitting both arms uniformly and reporting only when every photon hits a distinct port gives decisive-event probability approaching exp(−1/(2α)). One-arm splitting uses every shot and devotes almost all ports to the parity whose collisions matter for the score.
