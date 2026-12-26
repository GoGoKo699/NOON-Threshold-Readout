# From photon-number multiplexing to NOON phase readout

The relative sign of a NOON state is invisible to direct occupation measurements in the input paths. Mix those paths on a balanced beam splitter and the sign selects one output parity. A threshold detector registers whether a mode is occupied. Splitting an output over several detectors gives a proxy for its photon count, and the project determines how well that proxy can preserve the parity bit.

The educational anchor is **Filippo M. Miatto, Akbar Safari, and Robert W. Boyd, _Explicit formulas for photon number discrimination with on/off detectors_**, *Applied Optics* **57**(23), 6750–6754 (2018). Section references below follow the published version. [Publisher DOI](https://doi.org/10.1364/AO.57.006750) · [Publisher full PDF](https://opg.optica.org/viewmedia.cfm?seq=0&uri=ao-57-23-6750)

## Targeted reading

| Read | Bring to the project |
|---|---|
| Section 2, including Eq. (1) | A passive splitter maps one occupied input into a uniform superposition over several output modes. A cascade of beam splitters can implement the map with vacuum auxiliary inputs. |
| Section 2A, especially Eq. (2) | For a Fock input, the click-count law is a classical occupancy problem. The Stirling number counts assignments that use every member of a chosen set of occupied bins. |
| Section 2B, main theorem and Eq. (10) | The theorem includes false counts and photon loss. Equation (10) gives the special case with no false counts. The project's [noise model](../science/detector-noise.md) states the particular laws it uses. |
| Section 4A | Multiplexed detections can be used to infer whether the right counts occurred in NOON-state heralding. In this project, the source already provides the NOON state and its photon number is known. The receiver reports its sign. |

| Anchor | Here | Meaning |
|---|---|---|
| $`N`$ in Eq. (2) | $`k`$ photons incident on the split arm in the worked example | The project uses $`N`$ for the total known photon count across both paths. |
| $`D`$ | $`m`$ on the split arm, with $`M=m+1`$ total detector modes | The unsplit arm can be read by its own on/off detector. |
| $`C`$ in Eq. (2) | $`d`$ in the worked example | The scalar click count is the size of the clicked subset. The main theorem allows the full subset $`C`$. |
| $`P_D(C\mid N)`$ | $`\Pr(d\mid k)`$ | A conditional occupancy kernel. The physical hypotheses in the project give different probability laws for $`k`$. |

## Worked example with three photons and a two-bin fanout

Prepare $`(|3,0\rangle + s|0,3\rangle)/\sqrt 2`$ with equal prior probability for $`s=+1`$ or $`s=-1`$. Set a balanced beam splitter so that the positive-phase arm has the same creation amplitude from both input paths, while the negative-phase arm has opposing amplitudes. Send the positive arm to an even two-way splitter with a vacuum input. Measure all three final modes with ideal on/off detectors.

Let $`k`$ be the number of photons in the positive arm before its fanout. The two path amplitudes for that occupation pattern add with relative sign $`(-1)^{3-k}`$. The normalized output distribution is therefore

```math
\Pr(k\mid s)=2^{-3}\binom{3}{k}\bigl(1+s(-1)^{3-k}\bigr).
```

For $`s=+1`$, $`k=1`$ and $`k=3`$ have probabilities $`3/4`$ and $`1/4`$. For $`s=-1`$, $`k=0`$ and $`k=2`$ have probabilities $`1/4`$ and $`3/4`$. The unsplit arm clicks exactly when $`k\lt3`$.

For each $`k\gt0`$, all $`k`$ photons land in a single positive bin with probability $`2^{1-k}`$. The other assignments use both bins. Hence the full record, up to exchange of the two equivalent positive bins, has the following distribution.

| Positive clicks $`d`$ | Unsplit arm click | $`\Pr(\text{record}\mid +)`$ | $`\Pr(\text{record}\mid -)`$ |
|---|---|---:|---:|
| 0 | Yes | 0 | $`1/4`$ |
| 1 | No | $`1/16`$ | 0 |
| 1 | Yes | $`3/4`$ | $`3/8`$ |
| 2 | No | $`3/16`$ | 0 |
| 2 | Yes | 0 | $`3/8`$ |

The parity score $`g=(-1)^{3-d}`$ uses just the positive-arm clicks. It guesses plus when $`d=1`$ and minus otherwise. Its equal-prior success probability is $`23/32`$, so its contrast $`2P_{\rm succ}-1`$ is $`7/16`$. If the decoder also uses the unsplit arm click, the best decision for this three-detector apparatus changes on the record $`d=2`$ with no unsplit click. It succeeds with probability $`13/16`$. Every record enters both success calculations.

## When a dark click changes the decision

In this section $`d`$ denotes the probability of a dark event at each detector, called $`\epsilon`$ in Section 2B of the paper. We write $`c`$ for the recorded count in the split arm. A false click occurs independently of any photon loss.

Try two photons, one balanced mixer and one detector on each arm. With unit transmission the plus sign sends both photons to the same port. The minus sign puts one at each. A dark event at the empty port turns a plus record into a coincidence with probability $`d`$. The minus record always shows a coincidence. Thus full-record total variation is $`1-d`$, or $`7/8`$ at $`d=1/8`$. Connecting an extra detector to vacuum leaves the decision unchanged because its random bit is independent of the sign.

Now fan out one arm over $`L`$ bins. Given $`r`$ occupied bins, each of the $`L-r`$ empty ones independently reverses the parity score with probability $`d`$. The conditional mean score acquires a factor $`(1-2d)^{L-r}`$. This explains why using every available bin can hurt. In the [large-fanout calculation](../science/detector-noise.md#finite-decay-estimate-for-many-bins), the collision penalty decreases as $`N^2/(4L)`$ and the dark penalty grows as $`2dL`$. Equating them suggests a width of $`N/\sqrt{8d}`$ when $`d\gt0`$.

To test whether another decoder can beat this rate, look at a single clicked port. The term for zero photons has weight equal to the dark probability. Every positive occupation contributes its full complex interference amplitude, since the port already clicks. The [coefficient calculation](../science/noisy-converse.md#the-interference-carried-by-a-click) joins these alternatives across all ports, preserving the known photon number. It leads to a bound for all static passive interferometers, including those with nonuniform splitting.

## From occupancy to the theorem

The worked example uses the anchor's occupancy kernel after a two-path interference calculation. For an arbitrary receiver, the interference amplitudes carry complex phases that depend on the output mode. Summing those amplitudes over every occupation compatible with a click support gives the [signed occupancy identity](../science/model.md). The [uniform converse](../science/uniform-bounds.md) finds phase cancellation within those compatible occupations even when the optics and the decoder are optimized.

There is a further question once the detector count is quadratic in $`N`$. The [critical-window proof](../science/critical-window.md) controls the few repeats that survive a small refinement of any receiver. The [construction](../science/construction.md) reaches the resulting constant with a single fanout arm and one parity bit. The [milestone map](MILESTONES.md) traces these steps and points to the finite checks.
