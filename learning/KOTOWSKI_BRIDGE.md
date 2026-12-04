# Reading a phase from output occupations

Marcin Kotowski and coauthors develop a Fourier readout for the overlap invariants of independently prepared photons in *Characterizing Photonic Partial Distinguishability Through Gram-Matrix Tomography*. The paper provides shared background for the photonic-cycle and NOON readout problems. [Version 1](https://arxiv.org/abs/2610.06736v1)

| Read | Bring to these results |
| --- | --- |
| Section II, especially Eqs. (5)–(7) | A passive optical measurement sees the external degrees of freedom. Permutation weights from the internal states factor into overlap products on their cycles. |
| Section IV, Fourier method, especially Eqs. (46)–(47) | The Fourier interferometer diagonalizes a cyclic shift. Its eigenphase is the sum of the output labels weighted by their photon counts. |
| Section 2A of Miatto, Safari, and Boyd | A fanout on one mode maps incident photon numbers to click counts by an occupancy kernel. [Multiplexing bridge and worked example](MIATTO_SAFARI_BOYD_BRIDGE.md) |

## An exercise with two output modes

Let the two detector-mode labels be 0 and 1. Weight each photon by its output label in the length-two Fourier score. Show that the product of phases is $`(-1)^{m_1}`$, where $`m_1`$ is the count in mode 1. Check directly that the balanced two-path mixer gives this same count parity in the NOON sign rule. The anchor uses the length-two case to measure an overlap magnitude of two separately prepared photons. Here, the input is a coherent superposition of two Fock paths, and parity reports their relative sign. [NOON construction](../science/construction.md)

Next compare occupations $`(3,1)`$ and $`(2,2)`$. With four photons, both occupations give the same clicked support, but they assign opposite signs to $`(-1)^{m_1}`$. This is the loss of multiplicity that fanout addresses. In the photonic-cycle setting a collision-free record recovers all multiplicities, hence the full weighted Fourier sum. The two sharp converses quantify how much of their respective signals can survive those hidden multiplicities. [Comparison](../science/cycle-comparison.md)
