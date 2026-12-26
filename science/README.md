# Science of NOON threshold readout

A NOON state encodes a relative phase between two ways of placing all N photons in one arm. A balanced mixer turns the sign into the parity of an output occupation. An on/off detector measures only whether a port is occupied, so additional photons in the same port are invisible. The main question is how much of the sign survives when a receiver can choose the entire passive interferometer.

| Start here | Scientific role |
| --- | --- |
| [Model and signed occupancy](model.md) | State preparation, access model, full click likelihood, and reduction to conditional phases |
| [One-arm construction](construction.md) | Optical recipe, exact finite-size decoder, and asymptotic contrast |
| [Detector and copy tradeoff](uniform-bounds.md) | Universal exponential-order converse, matching copy bounds, and local Fisher information |
| [Sharp quadratic window](critical-window.md) | Collision approximation and optimal one-shot limit at a fixed ratio of modes to squared photon number |
| [Structure of optimal receivers](stability.md) | Necessary optical overlap and phase arrangement at equality |
| [Detector loss and dark counts](detector-noise.md) | Exact loss factor and a dark-count law for the one-arm architecture |
| [Optimal noisy readout](noisy-converse.md) | Best one-shot decay rate above and below the useful fanout width, and the joint conditions for bounded repetitions |
| [Photonic-cycle comparison](cycle-comparison.md) | A related threshold limit for cycle-coefficient Fisher information at a quadratic detector budget |

Two parts of the converse matter physically. The outputs associated with the two input arms must be orthogonal, so their optical overlaps have phases whose weighted mean is zero. Threshold detection adds together number records that share the same support. An extra photon in a clicked port is therefore an unobserved phase, and those phases can cancel. The sharp proof quantifies this cancellation even for receivers with highly unequal port weights.

With dark events, a clicked port can also contain no photons. The noisy bound groups all possible occupations of that port in one series, then extracts the known total photon number. The same orthogonality condition forces a penalty for both missing and extra counts. Even an unlimited supply of detectors cannot keep sign contrast bounded away from zero when $`N^2d\to\infty`$.

The quadratic threshold is a property of the specified measurement primitive. It applies to distinct on/off readings of a static optical fanout. Copy preparation, detector dead time, calibration, and within-shot dynamical optical control are separate resources.
