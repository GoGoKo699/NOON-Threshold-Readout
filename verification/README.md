# Reproduce the readout checks

From the repository root, run the following with Python 3.10 or later.

```bash
python verification/verify_readout.py
```

Pass `--write-results` to refresh [the saved results](results.json). The verifier uses the Python standard library.

- **Complex optical columns.** For 60 seeded networks, compare direct normalized Fock-state amplitudes with the inclusion–exclusion transform of the weights `conj(u[j]) * v[j]`. Check the phase-dependent click probabilities, the total-variation and Fisher inequalities, and the finite refinement bound.
- **Two ports and asymmetric readout.** Use exact rational arithmetic to compare the one-arm recurrence with the full click distribution and to check the two-port even and odd formulas.
- **Detector noise.** Independently thin each Fock occupation at detector efficiency `eta` and enumerate additional dark clicks. Compare the resulting score with the loss factor and the dark-count weight in the recurrence.
- **Critical window.** Evaluate the asymmetric decoder at three detector-to-photon-squared ratios and compare its contrast with the analytical limit. The verifier reports finite construction values. The general receiver bound follows from the proof in [the critical-window analysis](../science/critical-window.md).

## Checks of the noisy bound

The same command runs the following checks for the [arbitrary-network result](../science/noisy-converse.md).

- **Signed coefficients.** For 20 seeded complex networks and two relative phases each, evaluate both full Fock laws, apply independent dark bits to their supports, and subtract. Compare every resulting half-difference with the degree-$`N`$ coefficient from the product of silent and clicked factors. The two phases probe both components of the complex amplitude. The tolerance is $`2\times10^{-12}`$.
- **Refinement.** For each network, split a port into two dark-free children and halve the dark probabilities on the other ports. Merge the children by OR and add independent dark events. Check that every complex coefficient returns to its original value.
- **Idle detector.** An exact two-photon calculation at dark probability $`1/8`$ gives total variation $`7/8`$ with either two detectors or an extra vacuum port. This rules out attributing an independent contrast penalty to every installed detector.
- **Decay regimes.** For $`d=1/(2N)`$ the useful width is $`N^{3/2}/2`$. Evaluate the finite signed recurrence with budgets $`N^{3/2}/4`$ and $`N^{3/2}`$ for $`N=100,400,1600`$. At unit transmission, the ratios of negative log contrast to the predicted exponent reach 0.989351 and 0.987421 at the largest size. These are tests of the construction. The uniform upper bound and the necessity of all three conditions for bounded shots follow from the proof.
