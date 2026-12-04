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
