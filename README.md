# NOON Threshold Readout

How many on/off detectors are needed to read the relative sign of an N-photon NOON state?

With a static passive interferometer, vacuum inputs, and ideal threshold detectors, a fixed number of shots requires a quadratic number of detector modes. When the number M of detector modes grows as αN², the optimal single-shot success probability for equal priors converges to

```math
\frac{1+\exp[-1/(4\alpha)]}{2}.
```

A balanced beam splitter followed by uniform fanout on **one** output arm attains the limit. Count clicks in that arm and use their parity, together with the known parity of N, to report a sign on every shot. The upper bound allows arbitrary static optical mixing and the full click pattern. An ideal number-resolving detector can read the parity directly after the two-port mixer.

| Question | Result |
| --- | --- |
| How does a subquadratic detector budget affect copies? | The logarithm of the minimum fixed-confidence shot count scales as $`1+\min\{N,N^2/M\}`$. [Uniform bounds](science/uniform-bounds.md) |
| How do I build and use the receiver? | Use one balanced mixer, a passive splitter tree, and a parity rule. [Construction](science/construction.md) |
| Can another optical network beat this limit? | The critical converse covers arbitrary column amplitudes, phases, and nonuniform fanout. [Sharp limit](science/critical-window.md) |
| What do nearly optimal receivers look like? | Almost all ports carry near-uniform weight of one phase. Half the optical overlap weight belongs to the opposite phase and concentrates on a vanishing fraction of ports. [Structure](science/stability.md) |
| What changes with detector imperfections? | Uniform pure loss multiplies sign contrast by the probability that all photons survive. Independent false clicks create a detector-count tradeoff for the one-arm receiver. [Noise](science/detector-noise.md) |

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
