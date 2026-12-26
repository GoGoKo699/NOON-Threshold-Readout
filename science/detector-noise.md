# Uniform loss and independent dark clicks

Every output first undergoes pure loss of the same transmissivity
$`\eta\in[0,1]`$. An ideal threshold detector clicks if at least one
photon survives. On every output, an independent dark event of
probability $`d\in[0,1]`$ also causes a click. A dark event on an
already clicked detector leaves the record unchanged.

## Exact reduction for uniform loss

Identical loss channels commute with a passive interferometer. In a
beamsplitter dilation of each loss channel, this follows by applying the
same passive mode change to the vacuum environment. Place loss before the
interferometer. For the NOON signs, the difference of the input density
operators is $`|N,0\rangle\langle 0,N|+|0,N\rangle\langle N,0|`$.
In the dilation, losing any photons from $`|N,0\rangle`$ and
$`|0,N\rangle`$ gives different environment occupations. Their trace
leaves only the cross term in the common vacuum environment, with factor
$`\eta^N`$. This calculation holds for $`N\ge 1`$.

Write $`A_C`$ for the ideal signed multinomial amplitude of support $`C`$
in a fixed interferometer. For the observed support $`D`$, the dark-click
channel has transition probabilities

```math
Q_d(D\mid C)=\mathbf 1_{C\subseteq D}
 d^{|D\setminus C|}(1-d)^{M-|D|}.
```

If $`P_+`$ and $`P_-`$ are the noisy click laws, their difference is

```math
P_+(D)-P_-(D)=2\eta^N\mathrm{Re}\sum_C Q_d(D\mid C)A_C.
```

In particular, if $`V^{\ast}(N,M;\eta,d)`$ is the optimum one-shot total
variation over the static passive interferometers and their full noisy
records, then

```math
V^{\ast}(N,M;\eta,d)
=\eta^N V^{\ast}(N,M;1,d)
\le \eta^N V^{\ast}(N,M;1,0).
```

Equality in the first relation also holds for an individual fixed
interferometer. The inequality follows by contraction under the
dark-click channel. The equal-prior mixture of the two noisy laws
includes the outcomes from loss sectors with fewer than $`N`$ photons.

## Exact parity response for the asymmetric receiver

Use a balanced mixer, fan the positive arm into $`L=M-1`$ equal bins,
and send the negative arm to the dump. Let $`R_k`$ be the number of
occupied positive bins after placing $`k`$ photons independently and
uniformly in the $`L`$ bins. For $`r\in\{0,\ldots,L\}`$, use the
recurrence

```math
p_0(r)=\mathbf 1_{r=0},\qquad
p_{k+1}(r)=\frac rL p_k(r)+\frac{L-r+1}{L}p_k(r-1),
```

where $`p_k(r)=\Pr(R_k=r)`$ and states outside the range have weight
zero. An existing bin is hit with probability $`r/L`$. Any other hit
creates a new occupied bin. Conditional on $`R_k=r`$, the number of
extra positive clicks is $`\mathrm{Bin}(L-r,d)`$.

For $`c`$ observed positive clicks, score $`g(c)=(-1)^{N-c}`$. Define
the midpoint $`\mu_0=(\mathbb E_+g+\mathbb E_-g)/2`$ and contrast
$`\Delta=(\mathbb E_+g-\mathbb E_-g)/2`$. The signed sector comes
from all $`N`$ photons surviving. In its absolute occupancy law,
$`K\sim\mathrm{Bin}(N,1/2)`$ photons occupy the positive arm, and
the interference sign is $`(-1)^{N-K}`$. A dark count on an empty
positive bin multiplies the score by $`-1`$. Hence

```math
\Delta
 =\eta^N\mathbb E_{K,R_K}
 \left[(-1)^{K-R_K}(1-2d)^{L-R_K}\right].
```

The equal-prior mixture has equal absolute output weights for the two
diagonal Fock states. For each emitted photon the probability of
surviving into the positive arm is $`\eta/2`$. Thus for
$`K'\sim\mathrm{Bin}(N,\eta/2)`$,

```math
\mu_0=(-1)^N\mathbb E_{K',R_{K'}}
 \left[(-1)^{R_{K'}}(1-2d)^{L-R_{K'}}\right].
```

Both expressions are finite recurrences including all losses,
collisions and dark records. They determine the two means
$`\mathbb E_\pm g=\mu_0\pm\Delta`$. Comparing the sample mean to the
known midpoint, with the direction chosen by the sign of $`\Delta`$,
gives error probability at most
$`\exp(-n_{\mathrm{shot}}\Delta^2/2)`$ on either state when
$`\Delta\ne0`$.

The midpoint also satisfies

```math
|\mu_0|\le 1-\eta+\eta d+\frac{\eta^2(N-1)}{2L}.
```

To see this, reveal the dark bits and the first $`N-1`$ emitted
photons in the diagonal occupancy law. If there are $`c_0`$ clicks at
that point, the final photon creates a new positive click with
probability $`(\eta/2)(1-c_0/L)`$. Its conditional parity multiplier
is $`1-\eta+\eta c_0/L`$, which is nonnegative. Take expectations and
use $`\mathbb E c_0\le Ld+(N-1)\eta/2`$.

## Finite decay estimate for many bins

Let $`a_n(r)=\mathbb E[(-1)^{K-R_K}\mathbf 1_{\{R_K=r\}}]`$
in the absolute occupancy law for $`n`$ photons, with
$`K\sim\mathrm{Bin}(n,1/2)`$. Adding a photon in the negative
arm has probability $`1/2`$ and leaves the sign and count unchanged.
A positive photon in one of the $`r`$ occupied bins reverses the sign
without changing the count, with probability $`r/(2L)`$. A positive
photon in an empty bin increases the count and leaves the sign
unchanged. Thus

```math
a_0(r)=\mathbf 1_{r=0},\qquad
a_{n+1}(r)=\frac{1-r/L}{2}a_n(r)+
            \frac{1-(r-1)/L}{2}a_n(r-1).
```

All $`a_n(r)`$ on the range $`0\le r\le L`$ are nonnegative.
With independent fair Bernoulli variables $`X_j`$ and their partial
sums $`B_n=\sum_{j=1}^n X_j`$, the mass of this recurrence is

```math
S_N=\sum_r a_N(r)
=\mathbb E\prod_{n=0}^{N-1}(1-B_n/L).
```

This is a fair-coin recursion in which each step is attenuated by
$`1-r/L`$ before the current count stays fixed or increases by one.
When $`L/N\to\infty`$, the logarithm of the product is
$`-\sum_{j=1}^{N-1}(N-j)X_j/L+O(N^3/L^2)`$ uniformly over the
Bernoulli sequence. Averaging the leading exponential factorizes.
The logarithm of each factor
$`(1+e^{-(N-j)/L})/2`$ is $`-(N-j)/(2L)+O((N-j)^2/L^2)`$.
Consequently $`\log S_N=-N(N-1)/(4L)+O(N^3/L^2)`$.

The dark-click contrast divided by $`\eta^N`$ is
$`\sum_r a_N(r)(1-2d)^{L-r}`$. For $`0\le d\lt 1/2`$ and $`L\ge N`$,
it lies between $`S_N(1-2d)^L`$ and $`S_N(1-2d)^{L-N}`$.
For $`L/N\to\infty`$, $`d=o(1)`$ and $`\eta\gt0`$, this gives

```math
\log\Delta
=N\log\eta-\frac{N(N-1)}{4L}-2dL
  +O(N^3/L^2+Nd+d^2L).
```

For example, if $`d\to0`$ and $`N^2d\to\infty`$, a budget of order
$`N^2`$ allows the narrower choice $`L'\sim N/\sqrt{8d}`$.
It gives $`\log(\Delta/\eta^N)=-(1+o(1))N\sqrt{2d}`$ for this
receiver and score. The [arbitrary-network converse](noisy-converse.md)
shows that no other static passive receiver improves this leading
decay rate, even if its number of detectors is unrestricted.

## Critical dark probability and loss

Suppose $`L/N^2\to\alpha\in(0,\infty)`$ and $`N^2d\to\kappa\ge0`$
with finite $`\kappa`$. For nonzero $`\eta`$,

```math
\frac{\Delta}{\eta^N}\longrightarrow
\exp\left(-\frac1{4\alpha}-2\alpha\kappa\right).
```

The factor $`(1-2d)^{L-R_K}`$ converges uniformly for
$`0\le R_K\le N`$ to $`\exp(-2\alpha\kappa)`$. The positive-arm
collision defect $`K-R_K`$ converges to a Poisson variable of mean
$`1/(8\alpha)`$, whose parity expectation is $`\exp(-1/(4\alpha))`$.
If $`N(1-\eta)\to\lambda\ge0`$ with finite $`\lambda`$, the full
contrast therefore converges to

```math
\exp\left(-\lambda-\frac1{4\alpha}-2\alpha\kappa\right).
```

In this window the midpoint bound gives $`\mu_0\to0`$.

If $`dN^2\to0`$, the score preserves the ideal critical constant after
dividing out uniform loss. If $`dN^2\to\infty`$ with $`0\le d\le1/2`$,
the parity contrast divided by $`\eta^N`$ tends to zero. In the latter
case the finite formula gives

```math
|\Delta|\le\eta^N\exp[-2d(L-N)]
```

as soon as $`L\gt N`$. The two statements describe the dark-count scale
of this score. At $`dN^2\to\kappa\gt0`$, the general upper bound still
uses the ideal detector constant without the factor
$`\exp(-2\alpha\kappa)`$.

When the receiver can choose a smaller number $`L'`$ of positive
bins under the same detector budget, set $`L'/N^2\to\beta\le\alpha`$.
The same score has normalized limit
$`\exp[-1/(4\beta)-2\beta\kappa]`$. For fixed positive $`\kappa`$,
the best width in this family is
$`\beta=\min\{\alpha,(8\kappa)^{-1/2}\}`$. When $`\kappa=0`$, use the
full budget.

## Why the parity score attains the fixed receiver's limit

In the absolute signed occupancy law of the no-loss sector, put
$`U=K-R_K`$ and let $`F`$ count the new dark clicks in the positive
arm. The observed count is $`c=K-U+F`$. The distribution of $`U`$
given $`K=k`$ is within vanishing total variation of
$`\mathrm{Pois}(1/(8\alpha))`$, uniformly on
$`|k-N/2|\le N^{2/3}`$. In that region the equal-pair indicators
among the $`k`$ positive photons have mean total
$`\binom{k}{2}/L\to 1/(8\alpha)`$, Chen–Stein error
$`O(k^3/L^2)`$, and a triple hit has probability $`O(k^3/L^2)`$.
Outside the region the binomial probability tends to zero.
Given $`K,U`$, the dark count is $`\mathrm{Bin}(L-K+U,d)`$,
within vanishing total variation of $`\mathrm{Pois}(\alpha\kappa)`$
uniformly in the possible $`K,U`$, since $`d=O(N^{-2})`$ and $`K\le N`$.
Consequently the joint law of $`(K,U,F)`$ is within vanishing total
variation of the product of the given binomial and the two limiting
Poisson laws.

The signed mass of count $`c`$, divided by $`\eta^N`$ and multiplied
by $`g(c)`$, is
$`\mathbb E[(-1)^{U+F}\mathbf 1_{\{K-U+F=c\}}]`$.
A signed expectation with integrand bounded by one changes by
$`o(1)`$ in total absolute mass when we substitute the product law.
For any integer shift $`a`$, the binomial law changes by at most
$`2|a|\max_c\Pr(K=c)`$ in sum of absolute differences. This follows
from unimodality and telescoping shifts. Since the peak probability
is $`O(N^{-1/2})`$ and the limiting Poisson shift $`U-F`$ has finite
first absolute moment, the signed mass after multiplication by $`g`$
is within $`o(1)`$ in sum of absolute differences of

```math
e^{-1/(4\alpha)-2\alpha\kappa}\Pr(K=c).
```

The positive support is exchangeable within each count $`c`$, so the
identities of the clicked positive bins do not further increase the
total variation. The dump fails to click in the no-loss absolute
occupancy law with probability at most $`2^{-N}`$. Its omission
changes the normalized total variation by $`O(2^{-N})`$.
Thus for this fixed interferometer the optimal normalized total
variation converges to $`\exp(-1/(4\alpha)-2\alpha\kappa)`$, exactly
the score's limit. For fixed positive $`\alpha`$ and finite positive
$`\kappa`$, the optimal constant over all interferometers remains open.
The [general noisy theorem](noisy-converse.md) determines when bounded
repetitions suffice without needing that constant.
