# The exact limit at quadratic detector count

Let $`V_N(M)`$ be the largest total-variation distance between the two click laws in the [static passive model](model.md). For $`M/N^2\to\alpha\in(0,\infty)`$,

$$
\lim_{N\to\infty}V_N(M)=\exp[-1/(4\alpha)].
$$

The bounds are uniform when $`M/N^2`$ lies in a compact subset of $`(0,\infty)`$. In that range,

$$
V_N(M)=\exp[-N(N-1)/(4M)]+O(N^{-1/4}).
$$

With equal priors, the optimum one-copy success probability is $`(1+V_N(M))/2`$. The minimum detector count reaching a fixed total variation $`v\in(0,1)`$, divided by $`N^2`$, tends to $`1/[4\log(1/v)]`$. This follows from the limit and monotonicity in $`M`$, since adding an unused vacuum output preserves the original click law.

## A receiver that attains the limit

Apply a balanced beam splitter to the two input paths. Keep one of its output modes and divide the intensity of the other equally among $`m=M-1`$ modes. In the resulting interference distribution, the unsplit mode has $`p=1/2`$ and phase $`-1`$. Each split mode has $`p=1/(2m)`$ and phase $`+1`$, and $`W=1`$. A binary splitter tree realizes this distribution with $`m`$ beam splitters including the first splitter, depth at most $`1+\lceil\log_2 m\rceil`$, and $`m-1`$ vacuum inputs.

Let $`D`$ be the number of occupied split modes and $`K`$ the number of draws in those modes in the interference calculation. Score the observed support with $`g=(-1)^{N-D}`$. The hidden interference phase is $`(-1)^{N-K}`$, so the score’s separating correlation is $`\mathbb E(-1)^{K-D}`$. This is half the difference of the mean scores on the two inputs. It lower bounds the total variation, and the receiver assigns a score to every trial.

An exact recursion gives the correlation. After $`n`$ draws, let $`a_n(d)=\mathbb E[(-1)^{K-D}\mathbf{1}_{D=d}]`$, with $`a_0(0)=1`$ and all other initial entries zero. A draw in the unsplit mode contributes $`1/2`$ to the same $`d`$. A repeat in a split mode contributes $`-d/(2m)`$ to the same $`d`$. A draw in a fresh split mode contributes $`(1-d/m)/2`$ to $`d+1`$. Thus each mass $`a_n(d)`$ contributes $`(1-d/m)a_n(d)/2`$ to each of $`a_{n+1}(d)`$ and $`a_{n+1}(d+1)`$, with zero contribution once $`d=m`$. All the coefficients $`a_n(d)`$ are nonnegative. By symmetry of the split ports, the parity score is a Bayes rule for the record of their threshold bits.

The same recursion is a fair-coin expectation. Let $`D_k`$ count heads in the first $`k`$ flips, starting with $`D_0=0`$. Then the separating correlation equals

$$
\sum_d a_N(d)=\mathbb E\prod_{k=0}^{N-1}(1-D_k/m),
$$

with the weight set to zero on paths that reach $`D_k=m`$ before the product ends. For $`m\ge 2N`$, the logarithm of the product is $`-\sum_kD_k/m+O(N^3/m^2)`$ uniformly over paths. Write $`\sum_kD_k=\sum_{i=1}^{N-1}(N-i)B_i`$ with independent fair bits $`B_i`$. Their generating function gives

$$
\log\mathbb E\exp\left(-\frac{1}{m}\sum_kD_k\right)
=\sum_{i=1}^{N-1}\log\frac{1+e^{-(N-i)/m}}{2}
=-\frac{N(N-1)}{4m}+O(N^3/m^2).
$$

The all-trial parity receiver therefore has correlation $`\exp[-N(N-1)/(4m)+O(N^3/m^2)]`$. This yields the matching lower bound at quadratic detector count.

## Converse for all passive interferometers

For interferometer columns $`u,v`$, take $`z_j=\overline{u_j}v_j`$, $`W=\sum_j|z_j|`$, $`p_j=|z_j|/W`$ and $`\xi_j=z_j/|z_j|`$ where $`p_j>0`$. Choose any unit phase at zero weights. There is zero visibility if $`W=0`$. Otherwise $`W\le1`$ and $`\sum_jp_j\xi_j=0`$. For independent labels $`J_1,\ldots,J_N`$ of law $`p`$, write $`C=\{J_1,\ldots,J_N\}`$ for their support and $`X=\prod_i\xi_{J_i}`$. The click interference amplitude is $`A_C=W^N\mathbb P(C)\mathbb E[X\mid C]`$. Taking the modulus as a bound on its real part gives

$$
V(U)\le W^N\mathbb E|\mathbb E[X\mid C]|.
$$

### Refine the support and control collisions

Set $`h=N^{-7/4}`$. Split port $`j`$ into $`\max\{1,\lceil p_j/h\rceil\}`$ equal vacuum fanout ports, so each child inherits the parent’s phase and carries an equal share of its weight. This transforms the columns by a passive isometry and preserves $`W`$ and $`\sum p_j\xi_j`$. The refined count $`M^\prime`$ satisfies $`M\le M^\prime\le M+1/h`$, and every refined $`p_j\le h`$. The coarse click pattern is a deterministic function of the refined one, so the refined distance bounds $`V(U)`$ from above. All quantities below use the refined weights and phases.

Put $`Q=\sum_jp_j^2`$, $`Q_\xi=\sum_jp_j^2\xi_j`$ and $`R=\sum_jp_j^3`$. Then $`1/M^\prime\le Q\le h`$ and $`R\le h^2`$. Let $`L=\sum_{i\lt j}\mathbf 1_{J_i=J_j}`$ count colliding pairs and $`r=N-|C|`$. The probability of any triple is at most $`\binom N3R`$, and $`r=L`$ when there are no triples. The pair indicators have mean $`Q`$. Each indicator is independent of the collection on draw pairs disjoint from its own pair. A pair of distinct indicators sharing one draw index has joint mean $`R`$. The following bound is due to Arratia, Goldstein and Gordon. [Poisson approximation theorem](https://doi.org/10.1214/aop/1176991491)

$$
d_{\mathrm{TV}}\bigl(\mathcal L(L),\mathrm{Pois}(\mu)\bigr)
=O(N^3(Q^2+R)),\qquad \mu=\binom N2Q.
$$

The same approximation for $`r`$ has error $`O(N^3h^2)`$ after including the probability of a triple. Also $`\mathbb E r\le\mu`$ and $`\mathbb E r^2=O((N^2Q)^2)`$ in the range under consideration. For the second moment, use $`r\le L`$ and bound its square by the diagonal contribution $`\mu`$, the disjoint-pair contribution $`O(N^4Q^2)`$ and the overlapping-pair contribution $`O(N^3R)`$. Here $`N^2Q`$ is bounded below and $`R\le hQ`$.

### Average the repeat phases

Reveal whether a triple occurred in addition to $`C`$. The conditional-modulus expectation can only increase. On the no-triple event there are exactly $`r`$ doubled labels in $`C`$. Given $`C`$ and that event, their unordered set $`T\subseteq C`$ has mass proportional to $`\prod_{j\in T}p_j`$. This follows from the multinomial weight, since every occupied label occurs once and choosing each doubled label contributes a factor $`p_j/2`$.

Write $`s_C=\sum_{j\in C}p_j`$ and $`t_C=\sum_{j\in C}p_j\xi_j`$. The phase of one occurrence of each label in $`C`$ has unit modulus. For the doubled labels, consider $`r`$ independent draws on $`C`$ of probabilities $`p_j/s_C`$. Conditional on being distinct, their unordered set has exactly the law of $`T`$. The probability of a repeat in these draws is at most $`\binom r2h/s_C`$. The expectation of their phase product without conditioning is $`(t_C/s_C)^r`$. Since the product has modulus one, conditioning on being distinct changes its expectation by at most twice the repeat probability. Hence the conditional modulus is at most $`|t_C/s_C|^r+O(r^2h/s_C)`$.

To make this estimate uniform, let $`s=\sum_{i=1}^N p_{J_i}`$ and $`t=\sum_{i=1}^N p_{J_i}\xi_{J_i}`$. Their means are $`NQ`$ and $`NQ_\xi`$, and their centered second moments are each at most $`NR`$. Removing repeat terms gives $`|s-s_C|,|t-t_C|\le rh`$. Chebyshev’s and Markov’s inequalities yield

$$
\mathbb P(s_C\lt NQ/2)=O\bigl(R/(NQ^2)+Nh\bigr)=O(Nh).
$$

On $`s_C\ge NQ/2`$, the expected repeat-conditioning error is $`O(\mathbb E[r^2]h/(NQ))=O(N^3h^2)`$. To replace $`|t_C/s_C|^r`$ by $`(|Q_\xi|/Q)^r`$, use the $`r`$-Lipschitz property of $`x\mapsto x^r`$ on $`[0,1]`$, with the power taken as one when $`r=0`$. Its error on that event is bounded in mean by

$$
O\left(\frac{\mathbb E[r(|s-NQ|+|t-NQ_\xi|)]+h\mathbb E[r^2]}{NQ}\right)
=O(N^{3/2}h+N^3h^2).
$$

The first term follows from Cauchy–Schwarz. On the complementary event the two moduli are bounded by one. Removing the triples event again costs at most its probability. With the Poisson approximation and the identity $`\mathbb E a^{\mathrm{Pois}(\mu)}=e^{-\mu(1-a)}`$ for $`0\le a\le1`$, the refined bound is

$$
V(U)\le W^N\left(\exp[-\binom N2(Q-|Q_\xi|)]+O(N^{-1/4})\right).
$$

### Use orthogonality to obtain the sharp constant

Choose a unit complex number $`b`$ in the direction of $`Q_\xi`$, with arbitrary choice if it vanishes. Put $`\delta_j=1-\mathrm{Re}(\overline b\xi_j)`$. Then $`0\le\delta_j\le2`$, $`\sum_jp_j\delta_j=1`$, and $`Q-|Q_\xi|=\sum_jp_j^2\delta_j`$. Cauchy–Schwarz and $`\sqrt\delta\ge\delta/\sqrt2`$ on this interval give

$$
Q-|Q_\xi|\ge \frac{(\sum_jp_j\sqrt{\delta_j})^2}{M'}\ge\frac{1}{2M'}.
$$

Since $`M^\prime=M+O(N^{7/4})`$, replacing $`M^\prime`$ by $`M`$ changes the exponent at quadratic detector count by $`O(N^{-1/4})`$. This proves the uniform upper bound. The same inequalities constrain the [structure of receivers that attain it](stability.md).
