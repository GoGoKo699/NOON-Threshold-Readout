# The detector and copy tradeoff

Write V_N(M) for the optimum single-shot total variation defined in the [model](model.md). There are positive absolute constants c and C such that for all sufficiently large N and all M at least two,

```math
c\min\{N,N^2/M\}\le -\log V_N(M)\le C\min\{N,N^2/M\}.
```

For any fixed error target strictly between zero and one half, let R_N(M) be the minimum number of copies. Classical feedback across shots is allowed. Then

```math
\log(1+R_N(M))=\Theta\!\left(1+\min\{N,N^2/M\}\right).
```

The added one inside the logarithm matters when a single shot suffices. For instance, if M/N² tends to infinity, the collision-free probability in the construction below tends to one and the error tends to zero in one shot. For subquadratic budgets the copy count diverges and the added one can be dropped.

Thus a proportional detector budget M of order N costs exponentially many copies. A quadratic budget is necessary and sufficient for fixed-confidence readout with a bounded number of copies. The [critical-window result](critical-window.md) gives the exact one-copy success for any fixed positive ratio M/N².

## A converse for arbitrary optical columns

Use the signed occupancy representation with p, ξ and Y from the model. Expose the first k = floor(N/2) fictitious independent labels and call their support T. From the later labels, expose their positions and identities only when a label lands outside T. This record determines the full observed support. Conditional on the finer record, the hidden labels are independent with probability law p restricted to T. Conditional Jensen and averaging over how many later draws fell in T give

```math
\sum_C|A(C)|\le W^N \mathbb E\!\left[
\left(1-p(T)+\left|\sum_{j\in T}p_j\xi_j\right|\right)^{N-k}\right].
```

The refinement is used only to prove a bound. A draw hidden in T adds a phase whose expected modulus can be strictly below one, even given every later label from outside T.

To quantify this contraction, project the unit phases on a real axis with second moment at least one half. The resulting real variable X has zero mean, so the means of its positive and negative parts are both at least one quarter. Hence each phase group defined by X at least 1/8 and X at most −1/8 has mass at least 1/8. The Euclidean separation of the groups on the unit circle is at least 1/4.

Discard from each group ports of weight less than 1/(16M), leaving mass at least 1/16. For either group, until the mass of discovered retained ports reaches a small absolute constant times min{1,k/M}, every new draw has conditional probability at least 1/32 of discovering a new such port. Each discovery adds weight at least 1/(16M). Couple the discoveries to Bernoulli trials of probability 1/32 until the threshold is met. A binomial lower-tail bound gives the threshold in both groups except with probability at most a constant times exp(−c′k).

Let w be the direction of the phase resultant on T, with any unit direction if that resultant is zero. One of the separated groups has all its phases at distance at least 1/8 from w, because two phases closer than that would violate the separation. Consequently the defect in the expression above is bounded below on the good event.

```math
p(T)-\left|\sum_{j\in T}p_j\xi_j\right|
=\frac12\sum_{j\in T}p_j|\xi_j-w|^2
\ \ge\ c''\min\{1,k/M\}.
```

With ρ = min{N,N²/M}, this gives V at most f+(1−f) exp(−cρ), with f bounded by a constant times exp(−c′N). For bounded ρ, use 1−V to get a lower bound proportional to ρ on −log V. For large ρ, use the sum of the two exponentially small terms and ρ at most N. This yields the claimed uniform lower bound on −log V_N(M).

## Matching order and copy cost

For M at least 2N, use an even number m of active ports by rounding M down to the nearest even integer. Mix the two paths on a balanced splitter, then fan out both arms uniformly to m/2 detectors each. Under the equal-prior mixture the resulting occupation has the uniform multinomial law. The probability of N distinct clicks, denoted q, is

```math
q=\frac{m(m-1)\cdots(m-N+1)}{m^N}.
```

When N ports click, the parity of the clicks in a specified arm determines the sign. The product for q is bounded below by exp(−C N²/M). This follows by applying a constant-factor bound on −log(1−x) to each j/m, which is at most one half. For M below 2N, use the balanced two-port mixer and test a named all-in-one-port event. Its probability is 2 raised to 1−N under one state and zero under the other. Either decisive event has equal-prior mixture probability on the claimed exponential scale. Repeat the chosen shot until a decisive record appears or a fixed budget is exhausted. For the balanced fanout, guess uniformly if the budget is exhausted. For the two-port test, report the sign that forbids the event if none occurs. In both cases the worst-state error decreases geometrically in the number of shots.

For the lower bound on copies, compare adaptive transcript laws one slot at a time, conditioning on their common earlier history in each hybrid. At a fixed history the same control rule is applied under either hypothesis, so changing a slot changes total variation by at most V_N(M). The transcript variation after r shots is at most rV_N(M). Fixed error below one half therefore requires at least a constant times 1/V_N(M) shots, as well as at least one shot.

## Local phase sensitivity

For a physical phase θ applied to one path, the relative Fock-state phase is φ = Nθ. Every term in classical Fisher information divided by N² is at most twice the modulus of its interference coefficient. Indeed, for a baseline a and amplitude modulus b at most a, the term is bounded using

```math
\frac{b^2\sin^2 x}{a+b\cos x}\le b(1-\cos x)\le 2b .
```

Use the regular limiting value where the denominator vanishes. Hence the same arbitrary-column suppression applies to a normalized local-information upper bound. The N-distinct-click patterns of the uniform receiver contribute exactly q to normalized Fisher information at quadrature. This is a local operating-point statement for a relative Fock phase, which is periodic in the physical phase with period 2π/N.
