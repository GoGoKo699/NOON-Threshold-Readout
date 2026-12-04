# Threshold readout of NOON signs and photonic cycles

[Photonic Cycle Phase Cost](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost) analyzes an indexed ring of independently prepared photons. The signed cycle coefficient is the product of neighboring internal-state overlaps around the ring. A Fourier interferometer converts its real part into a number-count score. The [cycle threshold theorem](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost/blob/main/science/threshold-readout.md) computes how much of that score's Fisher information survives when each detector reports only whether it clicked.

| Quantity | Fixed-photon-number NOON sign | Weak-overlap photonic cycle |
| --- | --- | --- |
| Source | Two coherent path branches for a known total of $`N`$ photons | One photon in each of $`n`$ input modes, with neighboring overlap magnitude $`r`$ and $`nr^4=O(1)`$ |
| Information measure | Total variation between the two sign distributions, equal to twice the optimum success probability minus one | Fisher information in the real cycle coefficient at zero |
| Limit at detector ratio $`\alpha>0`$ | Total variation $`e^{-1/(4\alpha)}`$ at $`M/N^2\to\alpha`$ | Information fraction $`e^{-1/(2\alpha)}`$ relative to number-resolving Fourier readout at $`M/n^2\to\alpha`$ |
| Attaining receiver | Balanced two-path mixer, uniform fanout of one arm, split-arm parity decoder on every shot | Fourier multiport, equal fanout of all outputs, score on records with $`n`$ clicks |
| Uniform pure loss | Sign contrast scales by $`\eta^N`$ for transmissivity $`\eta`$ per photon | Optimal threshold Fisher information per preparation is $`2\eta^n[e^{-1/(2\alpha)}+o(1)]`$ |

## How the collision arguments connect

Both converses use detector refinement to control collisions in arbitrary static passive networks with vacuum inputs. Split a highly weighted output into phase-preserving subports. Taking the logical OR of their clicks recovers the original click, so the refined record can only improve the bound. The number of extra ports is smaller than the quadratic detector budget.

For NOON, the two input columns generate one common distribution of interference phases. The [sharp converse](critical-window.md) controls the magnitude of the conditional phase, which bounds binary total variation. The [one-arm receiver](construction.md) uses the supplied total photon number to read the relative sign through the parity in just one split arm.

For the photonic cycle, each neighboring pair of input columns can generate its own phase distribution. The cycle theorem bounds a squared real posterior score and controls pair collisions with their input labels. Orthogonality yields a lower bound on the accumulated collision-induced attenuation over these distinct distributions. The $`n`$-click Fourier records attain the optimum asymptotically. Finite records with fewer clicks can still carry cycle information.

For both sources, the lower-photon-number sectors under uniform pure loss carry no sign dependence. The cycle's proper surviving subsets lack the complete overlap loop. In that model, $`n`$ clicks certify survival, and this intact contribution is sufficient for the asymptotic Fisher-information limit per prepared shot. [NOON detector noise](detector-noise.md) · [Cycle threshold theorem](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost/blob/main/science/threshold-readout.md)
