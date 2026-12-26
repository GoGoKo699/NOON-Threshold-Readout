# How much fanout is worth using?

Splitting one optical output more finely reduces the number of photons hidden by collisions. Each additional detector also gives a dark event a chance to change the inferred parity. Could a different interferometer or a decoder using **every** click tell these events apart well enough to beat that tradeoff?

## Optimal one-shot decay

Use the [static passive model](model.md) with at most $`M`$ output modes and the [noise model](detector-noise.md). Each photon survives independently with the same probability $`\eta`$, and each port has independent dark probability $`d`$. Let $`V^\ast`$ be the supremum of the total variation between the two full record laws, so the best equal-prior success is $`(1+V^\ast)/2`$. All logs below are natural.

For $`N\to\infty`$ define

```math
t=\max\left\{\frac{N}{2M},\sqrt{2d}\right\},\qquad
F=Nt-2M(t^2/2-d).
```

**Theorem.** If $`t\to0`$, $`Nt\to\infty`$ and $`\eta\gt0`$, then

```math
-\log(V^\ast/\eta^N)
= F+O\!\left(Nt^2+\log(1+Nt)\right)
\sim F .
```

In particular,

```math
F=
\begin{cases}
N^2/(4M)+2Md,&8dM^2\le N^2,\\
N\sqrt{2d},&8dM^2\gt N^2 .
\end{cases}
```

The hypotheses mean that $`M/N\to\infty`$, $`d\to0`$, and $`\max\{N^2/M,N\sqrt d\}\to\infty`$. Indeed $`Nt/2\le F\le Nt`$. The result includes the ideal case with $`M/N\to\infty`$ and $`M/N^2\to0`$. When $`N\sqrt d\to\infty`$ and $`d\to0`$, the second branch gives the best exponent even with an unlimited number of available ports. The upper bound is uniform for every finite budget above the crossover, and a finite splitter reaches it to leading order.

For zero transmission the states become indistinguishable. When $`N^2d`$ and $`M/N^2`$ both have finite positive limits, the [one-arm contrast](detector-noise.md#critical-dark-probability-and-loss) is known, but the best noisy one-shot constant over all networks remains open. The decay theorem does not resolve that constant.

## A matching receiver

Use the [balanced mixer and one-arm splitter](construction.md) with

```math
L=\min\{M-1,\lfloor N/\sqrt{8d}\rfloor\}
```

bins in the split arm, taking $`L=M-1`$ at zero dark probability. Use one mode on the other arm. Ignore any unused detectors and report the parity score on every shot. A collision hides a photon, whereas an additional dark click creates a spurious count. Either changes the score's sign when it changes the count by one.

Here $`L=N/(2t)+O(1)`$, so $`L/N\to\infty`$. The [finite receiver estimate](detector-noise.md#finite-decay-estimate-for-many-bins) gives its positive contrast $`\Delta`$ as

```math
\begin{aligned}
-\log(\Delta/\eta^N)
&=\frac{N(N-1)}{4L}+2dL\\
&\quad+O(N^3/L^2+Nd+d^2L)\\
&=F+O(Nt^2).
\end{aligned}
```

For the last equality, replacing $`L`$ by $`N/(2t)`$ costs $`O(t^2)`$ in the two leading terms, replacing $`N-1`$ by $`N`$ costs $`O(t)`$, and $`d\le t^2/2`$. The two leading terms then sum to $`Nt/2+Nd/t`$, equal to $`F`$ in both branches. The score gives $`V^\ast\ge\Delta`$. The balance of the two leading terms selects the width above. We next prove the matching limit for every passive network.

## A more informative measurement for the bound

By the [uniform loss identity](detector-noise.md#exact-reduction-for-uniform-loss) it suffices to prove the converse at unit transmission. For columns $`u,v`$, put $`W=\sum_j|\overline u_jv_j|\le1`$. If $`W=0`$ the sign has no effect. Otherwise define nonnegative weights $`x_j`$ and unit phases $`\xi_j`$ by

```math
x_j\xi_j=N\overline u_jv_j/W,\qquad
\sum_j x_j=N,\qquad \sum_j x_j\xi_j=0.
```

Use arbitrary phases at zero weight. The two sum rules hold by normalization and column orthogonality. In the absolute interference calculation, $`x_j`$ is the expected number of visits to port $`j`$.

Refine the observation as follows. This gives extra information to the decoder only for the proof.

- If $`x_j\gt8t`$, split the port equally into $`\lceil x_j/(8t)\rceil`$ child ports with the same phase and **zero** dark probability. Each child has weight greater than $`4t`$ and at most $`8t`$.
- On every other port reduce the dark probability to $`b_j=\min(d,tx_j)`$.

A vacuum splitter implements the first step. Take the logical OR of its children and add one independent dark bit with probability $`d`$ to simulate the original detector. On an unsplit port add a dark bit with probability $`(d-b_j)/(1-b_j)`$ by the same OR rule. These are valid probabilities for all sufficiently large $`N`$. Thus the original record is a postprocessing of the refined one. The refined total variation upper bounds the original, irrespective of its extra ports.

Reuse $`j,x_j,\xi_j`$ for the refined list, putting $`b_j=0`$ on children. Both sum rules and $`W`$ are unchanged. We have

```math
x_j\le8t,\qquad b_j\le tx_j,\qquad\sum_j b_j\le Nt .
```

The reduction of dark probabilities at very small weights makes all following estimates uniform even with arbitrarily many weak or unused outputs.

## The interference carried by a click

For a refined click set $`D`$ the complex interference amplitude is

```math
A_D=W^N\frac{N!}{N^N}[z^N]
\prod_{j\notin D}(1-b_j)
\prod_{j\in D}\left(e^{x_j\xi_j z}-1+b_j\right).
```

A silent port has no photons and no dark event. A clicked port can be empty with a dark event or can have any positive occupation, in which case its dark bit is immaterial. Multiplying the series and extracting degree $`N`$ gives the [signed multinomial law](model.md). The refined total variation is $`\sum_D|\mathrm{Re}\,A_D|\le\sum_D|A_D|`$.

On the unit circle $`z=e^{i\theta}`$ write

```math
c_j=\mathrm{Re}(\xi_j z),\qquad
B_j=|e^{x_j\xi_j z}-1+b_j|,\qquad
H_j=1-b_j+B_j .
```

Uniformly in angle and port,

```math
\log H_j=x_j-(1-c_j)(x_j^2/2+b_j)+O(x_j t^2).
```

To see this at $`x_j\gt0`$, divide the clicked factor by $`x_j\xi_j z`$. The quotient is $`1+x_j\xi_j z/2+b_j/(x_j\xi_j z)+O(t^2)`$. Its modulus is one plus the real part of the perturbation up to $`O(t^2)`$, since $`b_j/x_j\le t`$. Hence $`B_j=x_j+c_j(x_j^2/2+b_j)+O(x_jt^2)`$. Expanding the logarithm subtracts $`x_j^2/2`$ at second order. At zero weight $`H_j=1`$ exactly.

**Why lower the dark probability on weak ports?** Suppose we kept $`b_j=d=t^2/2`$ on a port of weight $`x_j=t^3`$, with $`\xi_j z=-1`$. For small $`t`$ the clicked factor $`e^{-x_j}-1+d`$ is positive, so $`\log H_j=-x_j`$ exactly. Substitution into the proposed expansion without clipping would give $`x_j-x_j^2-2d`$. The error is of order $`t^2`$, far larger than $`x_jt^2=t^5`$. The refined observation avoids this failure.

Let $`a=t^2/2-d\ge0`$. On an unsplit port,

```math
x_j^2/2+b_j\ge tx_j-a .
```

For $`b_j=d`$ this is the square $`(x_j-t)^2/2\ge0`$, and for $`b_j=tx_j`$ it is immediate. On a child the stronger inequality $`x_j^2/2\ge tx_j`$ follows from its lower weight bound. Only the unsplit ports need the allowance $`a`$, and there are at most $`M`$ of them. Since $`0\le1-c_j\le2`$ and $`\sum_j x_j(1-c_j)=N`$, summing yields

```math
\prod_j H_j\le \exp\bigl(N-F+O(Nt^2)\bigr).
```

This accounts for the original detector budget even after the refinement.

## Keeping the coefficient bound sharp

Summing the absolute Cauchy integrals over all records at once would leave a factor of order $`\sqrt N`$ from Stirling's formula. Its logarithm could dominate a slowly diverging $`F`$. We first restrict the sum to records whose click count lies near $`N`$.

**Central records.** Take $`\bigl|\lvert D\rvert-N\bigr|\le40Nt`$. At each angle the sum of the absolute integrands over these sets, before the common prefactor, equals

```math
\left(\prod_j H_j\right)
\Pr\left(\left|Y-N\right|\le40Nt\right),
```

where $`Y`$ is the sum of independent Bernoulli variables with respective probabilities $`B_j/H_j`$. This follows by expanding the product with click weight $`B_j`$ and silence weight $`1-b_j`$. The Bernoulli probabilities are $`x_j(1+O(t))`$, so the variance $`v`$ of $`Y`$ is $`N(1+O(t))`$. For any integer $`k`$, Fourier inversion gives

```math
\Pr(Y=k)\le\frac{1}{2\pi}\int_{-\pi}^{\pi}
\exp[-2v\sin^2(s/2)]\,ds=O(N^{-1/2}).
```

Indeed the squared modulus of a Bernoulli characteristic function of parameter $`p`$ is $`1-4p(1-p)\sin^2(s/2)`$. Use $`1-y\le e^{-y}`$ in the product and $`|\sin(s/2)|\ge |s|/\pi`$ in the integral. The central range contains at most $`1+80Nt`$ integers. Cauchy's coefficient formula, $`W\le1`$ and $`N!/N^N=O(\sqrt N e^{-N})`$ now give

```math
\sum_{D\ \mathrm{central}}|A_D|
\le O(1+Nt)\exp[-F+O(Nt^2)].
```

**Tail records.** Taking absolute values before summing the multinomial amplitudes bounds the tail by the corresponding probability for $`N`$ independent port labels with probabilities $`x_j/N`$, followed by the refined dark events. The omitted factor $`W^N`$ is at most one. The count is $`N`$ minus the number of repeated visits plus the number of new dark clicks. At each draw the conditional probability of a repeat is at most $`8t`$, since even $`N`$ occupied ports have total probability at most $`8t`$. The expected total of all dark bits is at most $`Nt`$.

For the repeat count $`R`$, iterating conditional expectations gives $`\mathbb E e^R\le\exp(8(e-1)Nt)`$. Independence gives the corresponding bound with $`8`$ replaced by $`1`$ for the total dark count. If the record is outside the central range, at least one of these counts exceeds $`40Nt`$. Exponential Markov bounds give a combined contribution at most $`2e^{-2Nt}`$.

Since $`F\le Nt`$, this tail is negligible. Combining the central and tail estimates with the receiver proves the theorem. In particular, removing the factor $`\sqrt N`$ only costs a factor polynomial in $`1+Nt`$.

## When does a fixed shot budget suffice?

For any fixed equal-prior error target strictly between zero and one half, **a bounded number of copies suffices if and only if**

```math
M=\Omega(N^2),\qquad
d=O(N^{-2}),\qquad
1-\eta=O(N^{-1}).
```

This statement permits arbitrary sequences of detector parameters, even outside the decay theorem. The receiver can use earlier records to choose the next passive network.

For sufficiency use $`L=\lfloor cN^2\rfloor`$ bins with any fixed $`c\gt0`$ small enough to fit the budget for all sufficiently large $`N`$. The [one-arm recurrence](detector-noise.md#finite-decay-estimate-for-many-bins) gives a contrast bounded away from zero. The signed masses at each positive-arm click count are nonnegative before adding dark events. Consequently

```math
\Delta\ge\eta^N(1-2d)^L\exp[-1/(4c)+o(1)] .
```

The transmission and dark factors stay bounded away from zero because $`N(1-\eta)`$ and $`Ld`$ are bounded. Repeating and comparing the sample mean with the calibrated midpoint gives the target error with a constant number of copies.

For necessity the [transcript bound](uniform-bounds.md) gives total variation at most $`kV^\ast`$ for $`k`$ copies, including classical adaptation. Failure of the detector or transmission condition provides a subsequence with $`M/N^2\to0`$ or $`N(1-\eta)\to\infty`$. The ideal converse or the factor $`\eta^N`$, respectively, forces $`V^\ast\to0`$. If the dark condition fails, take a subsequence with $`N^2d\to\infty`$. Reduce the dark probability to $`\min(d,1/N)`$ and allow arbitrarily many ports. The original trial can be simulated by adding independent dark events. The unlimited-width decay bound now forces even this improved visibility to vanish. This proves necessity.

These conclusions concern the best single-shot contrast and the threshold for bounded repetitions. The leading constant in the logarithm of a diverging optimal copy count does not follow from the one-shot exponent.
