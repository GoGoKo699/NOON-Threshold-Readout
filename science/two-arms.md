# Using both click counts to correct parity

Consider the two signs of the $`N`$-photon NOON state under [uniform loss and independent dark clicks](detector-noise.md). Let $`M/N^2\to1`$, $`N^2d\to1`$ and $`\eta\gt0`$. Here $`M`$ counts available threshold detectors, $`d`$ is their dark probability and $`\eta`$ is the common transmissivity. Use a balanced mixer, then fan the negative and positive outputs into respectively $`\lfloor 3N^2/5\rfloor`$ and $`\lfloor N^2/5\rfloor`$ equal bins with vacuum ancillas. Ignore the unused ports. Every trial receives a score.

If $`C_-, C_+`$ count clicks in the two arms, define

```math
s=N-C_--C_+,\qquad
h(s)=\begin{cases}
1 & s\ge 0,\\
(-1)^s & s\lt 0,
\end{cases}
\qquad
g=(-1)^{C_-}h(s).
```

Use the negative-arm parity when there are at most $`N`$ clicks. Above that count, switch to the parity inferred from the positive arm. An excess over $`N`$ indicates extra dark events, which occur more often on the wider arm. Deficits point to collisions, which occur more often on the narrower arm.

## The signed count law

Put $`\Delta=(\mathbb E_+g-\mathbb E_-g)/2`$. Commuting loss to the input shows that only the no-loss interference term contributes to this difference, with exact factor $`\eta^N`$. This identity does not discard shots with losses. Under the absolute law for that term $`K\sim\mathrm{Bin}(N,1/2)`$ photons go to the negative arm with interference sign $`(-1)^K`$. Conditional on $`K`$ the two arms have independent uniform occupancy laws. Write $`R_\pm`$ for photons in excess of occupied bins and $`D_\pm`$ for dark events on empty bins. Then

```math
\Delta/\eta^N
=\mathbb E\left[(-1)^{R_-+D_-}
 h(R_-+R_+-D_--D_+)\right].
```

With widths $`uN^2,vN^2`$ to leading order, the four counts in order $`R_-,R_+,D_-,D_+`$ converge in total variation to independent Poisson variables of means

```math
\left(\frac1{8u},\frac1{8v},u,v\right)
=\left(\frac5{24},\frac58,\frac35,\frac15\right).
```

Indeed, restrict to $`|K-N/2|\le N^{2/3}`$, missing probability $`o(1)`$. In an arm of width $`L`$ with $`m`$ photons the mean number of colliding pairs is $`\binom m2/L`$. Disjoint pair indicators are independent. The overlapping-pair terms in the [Poisson approximation](https://doi.org/10.1214/aop/1176991491) and the probability of any triple hit are $`O(m^3/L^2)=o(1)`$. Absent triples, pair count equals excess. Conditional on the occupations, the fresh dark count is binomial on between $`L-N`$ and $`L`$ trials, yielding the stated Poisson limit uniformly. The approximations thus hold jointly with the binomial $`K`$ independent of the four limiting counts.

## Exact limit for this receiver

In the limiting law, take the coefficients of $`z^s`$ with weight $`(-1)^{R_-+D_-}`$. The signed generating function on the unit circle is

```math
\sum_s a_s z^s
=\exp\left[-\frac{49}{30}+\frac5{12}z-\frac25 z^{-1}\right].
```

For $`s\ge0`$ the series for $`a_s`$ starts with a positive term and alternates. The ratio of successive magnitudes at index $`j\ge0`$ is $`1/[6(j+1)(j+s+1)]`$. For $`s\lt0`$ the same ratio holds with $`|s|`$, and the first sign is $`(-1)^s`$. Thus $`h(s)`$ chooses the correct sign for every coefficient.

The full support record offers no further limiting improvement for this interferometer. Uniform splitting makes the clicked identities exchangeable given each count. Multiply the signed count law by $`(-1)^{C_-}`$, a transformation preserving its absolute mass. After the joint Poisson replacement, its dependence on $`C_-`$ at fixed defects is a shift of $`K`$ by $`D_--R_-`$. Removing this shift changes the total absolute mass norm by at most $`2\max_k\Pr(K=k)\,\mathbb E|D_--R_-|=o(1)`$ by unimodality and telescoping, summed over all defects. The resulting signed law factors as $`\Pr(K=C_-)a_s`$. Consequently both the score contrast and the full total variation, normalized by $`\eta^N`$, tend to $`\sum_s |a_s|`$.

For a reproducible lower bound sum

```math
e^{-49/30}\sum_{i+j\le6}
\frac{(5/12)^i(-2/5)^j}{i!\,j!}\,h(i-j).
```

This gives $`0.3461503`$ to seven decimal places. The absolute tail is at most $`e^{-49/30+49/60}(49/60)^7/7!\lt0.000022`$. The limit exceeds $`0.34612`$.

## Comparison

The [one-arm result](detector-noise.md) gives $`\exp[-1/(4w)-2w]`$ for a uniform fan of width $`wN^2`$ and one dump. Its maximum is $`e^{-\sqrt2}\approx0.24312`$ at $`w=1/\sqrt8`$. Subquadratic widths have vanishing contrast by the ideal bound. Taking subsequences covers oscillating widths. The two-arm improvement holds even against optimal processing of those one-arm records.

[Miatto, Safari and Boyd](https://doi.org/10.1364/AO.57.006750) treat multiplexed click statistics. The additional operation here is to use the total click discrepancy to decide which parity is more reliable. The global critical constant over all passive networks remains open. This calculation addresses binary NOON contrast. The [cycle readout](cycle-comparison.md) has a different score and would need its own noise analysis.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_two_arms.py) with `python3 verification/check_two_arms.py`. Its final line ends in `OK`. The four-variable Poisson calculation checks the limiting count model. The analytic remainder bounds the comparison, while the global design optimum remains open.

[Learning route](../learning/README.md) · [Project overview](../README.md)
