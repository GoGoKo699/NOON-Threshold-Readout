# NOON Threshold Readout

How many on/off detectors are needed to read the relative sign of an N-photon NOON state? When do extra detectors stop helping?

With static passive optics, vacuum auxiliary inputs and independent detector noise, **a bounded number of shots suffices** at any fixed error target strictly between zero and one half exactly when three conditions hold together.

- The budget $`M`$ supplies at least a constant times $`N^2`$ detector modes.
- Each detector's dark probability $`d`$ is $`O(N^{-2})`$ per shot.
- The uniform loss probability $`1-\eta`$ per photon is $`O(N^{-1})`$.

A collision hides a photon. A dark click adds a spurious count. Finer splitting trades one error for the other. Even with unlimited detector modes, as $`d\to0`$ with $`N^2d\to\infty`$, the best single-shot total variation falls to $`\eta^N\exp[-(1+o(1))N\sqrt{2d}]`$. Fanout into about $`N/\sqrt{8d}`$ bins on one arm attains this rate. The [noisy readout theorem](science/noisy-converse.md) gives both sides of the budget crossover for arbitrary static passive optics and full click records.

## Ideal detectors

With a static passive interferometer, vacuum inputs, and ideal threshold detectors, a fixed number of shots requires a quadratic number of detector modes. When the number M of detector modes grows as αN², the optimal single-shot success probability for equal priors converges to

```math
\frac{1+\exp[-1/(4\alpha)]}{2}.
```

A balanced beam splitter followed by uniform fanout on **one** output arm attains the limit. Count clicks in that arm and use their parity, together with the known parity of N, to report a sign on every shot. The upper bound allows arbitrary static optical mixing and the full click pattern. An ideal number-resolving detector can read the parity directly after the two-port mixer.

## Using both click counts to correct parity

At one dark event per quadratic detector budget on average, a two-arm receiver retains more than 0.346 of the loss-normalized contrast. The best uniform one-arm parity design retains about 0.243. [Proof and example](science/two-arms.md)

## Reading guide

| Question | Result |
| --- | --- |
| How does a subquadratic budget of ideal detectors affect copies? | The logarithm of the minimum fixed-confidence shot count scales as $`1+\min\{N,N^2/M\}`$. [Uniform bounds](science/uniform-bounds.md) |
| How do I build and use the receiver? | Use one balanced mixer, a passive splitter tree, and a parity rule. [Construction](science/construction.md) |
| Can another optical network beat this limit? | The critical converse covers arbitrary column amplitudes, phases, and nonuniform fanout. [Sharp limit](science/critical-window.md) |
| What do nearly optimal receivers look like? | Almost all ports carry near-uniform weight of one phase. Half the optical overlap weight belongs to the opposite phase and concentrates on a vanishing fraction of ports. [Structure](science/stability.md) |
| What changes with detector imperfections? | Uniform pure loss multiplies sign contrast by the probability that all photons survive. The [one-arm noise calculation](science/detector-noise.md) gives exact finite scores. The [general bound](science/noisy-converse.md) fixes the optimal decay exponent. The optimal constant for finite positive limits of both M/N² and N²d remains open. |

The model charges every prepared copy and each measured spatial output mode or equivalent time bin. The two input paths share an internal optical mode, the total photon number is supplied, and the relative phase reference is calibrated. Across-copy classical adaptation is allowed.

The sister project [Photonic Cycle Phase Cost](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost) establishes the corresponding Fisher-information limit for a signed overlap cycle. The [cycle comparison](science/cycle-comparison.md) explains how the collision argument extends and why the two receiver designs differ.

## Read and reproduce

Start with the [scientific overview](science/README.md), or use the [learning route](learning/README.md) to work from detector statistics to the sharp bound. The [related-work comparison](references/RELATED_WORK.md) identifies the established occupancy formulas and the extra step needed to bound phase readout.

```bash
python verification/verify_readout.py
```

The [verification guide](verification/README.md) gives the tested finite cases and the [saved results](verification/results.json).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
