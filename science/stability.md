# Structure of asymptotically optimal receivers

Suppose $`M/N^2\to\alpha\in(0,\infty)`$ and a sequence of interferometers in the [static passive model](model.md) attains the [critical-window limit](critical-window.md) $`\exp[-1/(4\alpha)]`$. On the original detector ports, set $`z_j=\overline{u_j}v_j`$, $`W=\sum_j|z_j|`$, $`p_j=|z_j|/W`$ and $`\xi_j=z_j/|z_j|`$ at positive weights. Then $`N(1-W)\to0`$. There are orientations $`b_N`$ on the unit circle and sets of ports $`B_N`$ with $`|B_N|/M\to1`$ such that

$$
\max_{j\in B_N}\left(\left|Mp_j-\frac12\right|+|\xi_j+b_N|\right)
\longrightarrow 0.
$$

The other ports carry total overlap weight tending to $`1/2`$, and their phases concentrate at $`b_N`$ in the sense that

$$
\sum_{j\notin B_N}p_j|\xi_j-b_N|^2\longrightarrow0.
$$

Thus one phase occupies nearly all detector ports at nearly equal weights. The opposite phase carries half the weight on a vanishing fraction of the ports. The [asymmetric splitter tree](critical-window.md#a-receiver-that-attains-the-limit) realizes this geometry with one unsplit port.

## Proof

Use the vacuum fanout from the [converse](critical-window.md#refine-the-support-and-control-collisions), with refined count $`M^\prime=M+o(M)`$. In the following argument the weights and phases refer to the refined ports. Set $`Q=\sum p_j^2`$, $`Q_\xi=\sum p_j^2\xi_j`$, and choose $`b_N`$ in the direction of $`Q_\xi`$ (arbitrary if it vanishes). Let $`\delta_j=1-\mathrm{Re}(\overline{b_N}\xi_j)`$. The converse bounds the original visibility by

$$
W^N\left(
\exp\!\left[-\binom N2\sum_jp_j^2\delta_j\right]
+o(1)
\right)
$$

and gives $`M^\prime\sum_jp_j^2\delta_j\ge1/2`$. Attaining the limiting visibility forces $`W^N\to1`$ and $`M^\prime\sum_jp_j^2\delta_j\to1/2`$. Since $`1-W\le-\log W`$, this also gives $`N(1-W)\to0`$. In terms of the original optical columns,

$$
\sum_{j=1}^M (|u_j|-|v_j|)^2=2(1-W)=o(1/N).
$$

From $`\sum_jp_j\delta_j=1`$ and the two inequalities giving the sharp constant, $`\sum_jp_j\sqrt{\delta_j}\to1/\sqrt2`$. Therefore

$$
\sum_jp_j\left(\sqrt{\delta_j}-\frac{\delta_j}{\sqrt2}\right)\longrightarrow 0.
$$

The function in parentheses is positive on $`(0,2)`$ and vanishes at the endpoints. For each fixed $`\varepsilon\in(0,1)`$, the $`p`$-weight of the ports with $`\varepsilon\le\delta_j\le2-\varepsilon`$ tends to zero. The endpoint portions have weights tending to $`1/2`$ as $`N\to\infty`$ and then $`\varepsilon\downarrow0`$, because their total weight is one and the weighted mean of $`\delta_j`$ equals one.

To convert the weighted statement to a port-count statement, let $`J`$ be uniform on the refined ports and set $`Y=M^\prime p_J\sqrt{\delta_J}`$. Then $`\mathbb E Y=\sum_jp_j\sqrt{\delta_j}\to1/\sqrt2`$ and $`\mathbb E Y^2=M^\prime\sum_jp_j^2\delta_j\to1/2`$. Hence $`Y`$ converges to $`1/\sqrt2`$ in mean square. The fraction with $`Y<1/3`$ tends to zero. Every remaining port has $`p_J\ge1/(3\sqrt2 M^\prime)`$. It follows that the intermediate phase range $`\varepsilon\le\delta_J\le2-\varepsilon`$ contains a vanishing fraction of the ports for each fixed $`\varepsilon`$. Among ports with $`Y\ge1/3`$, the set $`\delta_J<\varepsilon`$ has fraction at most $`3\sqrt{\varepsilon}`$ because each such port weighs at least $`1/(3M^\prime\sqrt{\varepsilon})`$. Taking $`\varepsilon\downarrow0`$ proves that $`\delta_J\to2`$ in probability.

Together $`Y\to1/\sqrt2`$ and $`\delta_J\to2`$ give $`M^\prime p_J\to1/2`$ in probability, and $`|\xi_J+b_N|^2=2(2-\delta_J)\to0`$. The number of original ports that were split is at most $`M^\prime-M`$, and the total number of refined children of those ports is at most $`2(M^\prime-M)`$. Each unsplit port keeps its weight and phase, and $`M^\prime/M\to1`$. Thus the convergence in probability holds for the original uniform port law with scale $`M`$. Choosing a tolerance tending to zero sufficiently slowly gives the sets $`B_N`$ and the stated uniform bounds.

Finally $`\sum_{j\in B_N} p_j\to1/2`$ and $`\sum_{j\in B_N}p_j\delta_j\to1`$. Fanout preserves $`\sum_jp_j\delta_j=1`$, so the original ports outside $`B_N`$ satisfy $`\sum_{j\notin B_N}p_j|\xi_j-b_N|^2=2\sum_{j\notin B_N}p_j\delta_j\to0`$.
