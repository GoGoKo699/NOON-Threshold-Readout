# Project understanding map

The 30 milestones give a route from two-path interference to the optimal detector scaling. The first 12 connect optical amplitudes, detector records, and binary decision theory. The remaining 18 build the protocol and its converse, infer the architecture from the sharp ideal limit, and explain how detector noise changes the useful splitter width. Use the [multiplexing bridge](MIATTO_SAFARI_BOYD_BRIDGE.md) for the three-photon calculation and the [shared Fourier reading](KOTOWSKI_BRIDGE.md) for the connection to photonic cycles.

## Phase I · Background and preliminaries

### M01 Two path states and one sign

- **Question** — What varies between the two possible inputs?
- **Target** — Identify the common total photon number and path occupation probabilities, and locate the sign in the coherent superposition.
- **Dependencies and connection** — Begin with the two-mode Fock basis. The equal occupation laws motivate a receiver that mixes the paths.
- **Read** — [Model](../science/model.md).

### M02 A beam splitter acts on amplitudes

- **Question** — What does a passive beam splitter do to a path superposition?
- **Target** — Transform each creation operator with one column of a unitary and track the relative sign between the columns at each output.
- **Dependencies and connection** — M01. Linear mode transformations turn an input phase into output interference.
- **Read** — [Source bridge](MIATTO_SAFARI_BOYD_BRIDGE.md#targeted-reading) and [construction](../science/construction.md).

### M03 From a creation operator to occupations

- **Question** — Where does the multinomial factor come from?
- **Target** — Expand the power of one transformed creation operator, include the Fock-state normalization, and distinguish amplitudes from probabilities.
- **Dependencies and connection** — M02. This produces the occupation law for one populated input path.
- **Read** — [Model](../science/model.md).

### M04 General passive optics with vacuum

- **Question** — Which optical parameters can affect the two-path input?
- **Target** — Reduce an arbitrary passive device to its two occupied-input columns and explain why they are orthonormal.
- **Dependencies and connection** — M02–M03. The two columns encode the full class of admissible static receivers.
- **Read** — [Model](../science/model.md).

### M05 Number resolution reads a parity

- **Question** — Which information in the full occupation vector determines the sign after the balanced mixer?
- **Target** — Relate each output occupation to the parity of the photon count in the negative-phase arm.
- **Dependencies and connection** — M01–M03. The ideal number-resolving benchmark gives a concrete bit that threshold detection must approximate.
- **Read** — [Construction](../science/construction.md), [worked example](MIATTO_SAFARI_BOYD_BRIDGE.md#worked-example-with-three-photons-and-a-two-bin-fanout), and [two-output Fourier exercise](KOTOWSKI_BRIDGE.md#an-exercise-with-two-output-modes).

### M06 Threshold clicks reveal a support

- **Question** — How does a click pattern differ from an occupation vector?
- **Target** — Map each occupation to the set of nonempty output modes and exhibit two occupations that yield the same record.
- **Dependencies and connection** — M03 and M05. Losing multiplicity can hide which parity occurred.
- **Read** — [Model](../science/model.md) and [source bridge](MIATTO_SAFARI_BOYD_BRIDGE.md#targeted-reading).

### M07 Uniform fanout becomes occupancy

- **Question** — How can a single occupied path be spread uniformly over many modes?
- **Target** — Describe the balanced vacuum splitter tree and use the anchor's occupancy kernel to predict its click count.
- **Dependencies and connection** — M02–M03 and M06. The optical expansion matches the law from repeated independent draws of output labels.
- **Read** — [Source bridge](MIATTO_SAFARI_BOYD_BRIDGE.md#targeted-reading) and [construction](../science/construction.md).

### M08 Collisions introduce a quadratic scale

- **Question** — Why is the ratio of squared photon number to detector count relevant?
- **Target** — Obtain the probability of distinct labels under uniform fanout and explain its first correction as a count of pairs of draws.
- **Dependencies and connection** — M07. This estimates the performance of a particular readout before the general converse is considered.
- **Read** — [Uniform bounds](../science/uniform-bounds.md).

### M09 Separate the ordinary and interference terms

- **Question** — What changes in a record probability when the sign is reversed?
- **Target** — Write the probability as the average of the two individual-path probabilities plus a signed cross term.
- **Dependencies and connection** — M01 and M03–M06. The cross term contains every contribution to phase discrimination.
- **Read** — [Model](../science/model.md).

### M10 Total variation and decision success

- **Question** — How can two sets of record probabilities be translated into a single success figure?
- **Target** — Obtain equal-prior success from total variation and distinguish the best decoder from the success of a specified bounded score.
- **Dependencies and connection** — M09. This gives a common performance measure for parity rules and the full click record.
- **Read** — [Model](../science/model.md) and [worked example](MIATTO_SAFARI_BOYD_BRIDGE.md#worked-example-with-three-photons-and-a-two-bin-fanout).

### M11 A richer record can only help

- **Question** — Why can a converse study a receiver that reports more information than the actual apparatus?
- **Target** — Explain total-variation contraction under merging outcomes and relate it to conditional expectation of a signed quantity.
- **Dependencies and connection** — M06, M09 and M10. This principle justifies both proofs that reveal extra labels and the passive fanout used in the sharp converse.
- **Read** — [Uniform bounds](../science/uniform-bounds.md) and [critical window](../science/critical-window.md).

### M12 The operational detector problem

- **Question** — Exactly what is optimized, and which resources count?
- **Target** — State the input promise, one-copy receiver model, complete classical record, between-copy feedback allowance, and the detector and copy budgets.
- **Dependencies and connection** — M01–M11. Assemble the optical and statistical pieces into the problem the research solves.
- **Read** — [Model](../science/model.md).

## Phase II · Narrative and innovation

### M13 Signed occupancy for arbitrary columns

- **Question** — How does a two-column interferometer induce a complex weight on each label?
- **Target** — Express each click support's interference amplitude as a signed expectation over draws from the normalized cross weights. Identify the overlap factor and phase centroid.
- **Dependencies and connection** — M03–M04, M06 and M09. This representation separates absolute masses from the phases they carry.
- **Read** — [Model](../science/model.md).

### M14 A collision-free decision

- **Question** — When do on/off detector clicks give a perfect sign decision?
- **Target** — Specify a balanced signed output network and recover the parity whenever the total number of clicks equals the known photon number.
- **Dependencies and connection** — M05–M08 and M10. This gives a charged-shot construction near the quadratic scale.
- **Read** — [Construction](../science/construction.md) and [uniform bounds](../science/uniform-bounds.md).

### M15 A two-port fallback

- **Question** — What useful record remains when there are too few detectors for collision-free fanout?
- **Target** — Identify a bunching event exclusive to one hypothesis and compute its probability for a balanced two-port receiver.
- **Dependencies and connection** — M05–M06 and M10. The event gives an exponential-rate construction with only two detectors.
- **Read** — [Uniform bounds](../science/uniform-bounds.md).

### M16 Repetition and adaptive settings

- **Question** — Can classical feedback between copies remove a small one-copy discrimination signal?
- **Target** — Compare transcripts by substituting conditional laws one copy at a time. Relate the resulting bound to a fixed error target and count every copy.
- **Dependencies and connection** — M10–M12, M14 and M15. Single-copy limits imply the many-copy resource lower bound.
- **Read** — [Uniform bounds](../science/uniform-bounds.md).

### M17 Revealing the first set of labels

- **Question** — Which information can the proof reveal while leaving a useful set of hidden phases?
- **Target** — Describe revealing early labels and later labels outside their occupied set, and identify the resulting conditional phase average.
- **Dependencies and connection** — M11 and M13. The labels that arrive at already occupied bins can change the phase while leaving the click record fixed.
- **Read** — [Uniform bounds](../science/uniform-bounds.md).

### M18 Two separated phase groups

- **Question** — How does orthogonality ensure a supply of phases that cancel?
- **Target** — Use the zero complex phase centroid to obtain two separated phase groups with positive mass, then explain why an occupied set carrying both groups has a phase defect.
- **Dependencies and connection** — M04, M13 and M17. The optical constraint forces loss of information from repeated labels.
- **Read** — [Uniform bounds](../science/uniform-bounds.md).

### M19 The detector and shot law

- **Question** — Why does the uniform-fanout collision scale survive optimization over every static receiver?
- **Target** — Connect occupied mass in the two phase groups to a signal bound, and match its logarithmic order with the two constructions.
- **Dependencies and connection** — M14–M18. This yields the detector threshold with unrestricted decoding of the click record.
- **Read** — [Uniform bounds](../science/uniform-bounds.md).

### M20 Split one arm and decide on every shot

- **Question** — Why fan out just one of the two interferometer arms?
- **Target** — Build the balanced two-path mixer followed by a fanout on one output. Use known total photon number to infer the opposite arm's parity from the split-arm count.
- **Dependencies and connection** — M05–M07 and M13. Only collisions on the split arm disturb this decoder.
- **Read** — [Construction](../science/construction.md) and [worked example](MIATTO_SAFARI_BOYD_BRIDGE.md#worked-example-with-three-photons-and-a-two-bin-fanout).

### M21 Calculate the one-arm parity score

- **Question** — How can the finite receiver be evaluated without listing every click pattern?
- **Target** — Track the occupied-bin count and the sign changes caused by repeat arrivals. Relate the mean signed score to the success probability.
- **Dependencies and connection** — M07, M10 and M20. The occupancy recurrence supplies a finite check independent of the asymptotic converse.
- **Read** — [Construction](../science/construction.md) and [verification](../verification/README.md).

### M22 The achievable critical constant

- **Question** — What fraction of sign contrast survives when detector count is proportional to squared photon number?
- **Target** — Evaluate the parity effect of the repeat arrivals at that scale and identify the resulting exponential constant.
- **Dependencies and connection** — M08 and M20–M21. The attainable constant motivates a sharper converse than a bound on logarithmic order.
- **Read** — [Construction](../science/construction.md) and [critical window](../science/critical-window.md).

### M23 Refine heavy modes with a few extra ports

- **Question** — How can a converse control heavily weighted modes without assuming a balanced receiver?
- **Target** — Split heavy modes into phase-preserving subports, recover the original click by a logical OR, and check that the additional mode count is smaller than quadratic.
- **Dependencies and connection** — M04, M07, M11 and M13. The refinement makes rare-collision estimates uniform over original receivers.
- **Read** — [Critical window](../science/critical-window.md).

### M24 Poisson approximation for repeated labels

- **Question** — Why do the remaining pair collisions have a tractable distribution?
- **Target** — Identify the dependence between pair indicators, control triple hits, and connect the repeat count to a Poisson law.
- **Dependencies and connection** — M08 and M23. The proof imports a dependency-graph approximation and checks its hypotheses under the fanout refinement.
- **Read** — [Critical window](../science/critical-window.md).

### M25 Conditional repeat phases

- **Question** — What controls the phase contribution of a repeated mode once the clicked set is known?
- **Target** — Derive the repeat-subset weights from the multinomial law when triples are absent. Explain how sampling with replacement approximates the weighted subset and what the relevant weighted phase average is.
- **Dependencies and connection** — M13, M23 and M24. This step connects collision counts to the phase contrast of an arbitrary network.
- **Read** — [Critical window](../science/critical-window.md).

### M26 The sharp cancellation inequality

- **Question** — Which optical constraint fixes the numerical coefficient in the converse?
- **Target** — Express the collision-weighted phase defect with a phase direction, then use the zero first moment and a quadratic bound to get a detector-count lower bound on that defect.
- **Dependencies and connection** — M13, M18 and M25. The defect sets the maximum observable sign contrast.
- **Read** — [Critical window](../science/critical-window.md).

### M27 Match the critical-window bounds

- **Question** — How does a bound on the phase defect become an optimal success formula?
- **Target** — Average the conditional phase contribution over the repeat count, combine it with the one-arm construction, and translate the matching total variation into success probability.
- **Dependencies and connection** — M10 and M22–M26. Both bounds charge the same detector resources and use all trials.
- **Read** — [Critical window](../science/critical-window.md) and [construction](../science/construction.md).

### M28 What near equality says about a receiver

- **Question** — How does nearly attaining the constant constrain the mode weights and phases?
- **Target** — Identify the constraints from near saturation of the overlap and phase inequalities, and explain how most of the detector modes can carry just one of the two phase groups.
- **Dependencies and connection** — M20, M23 and M26–M27. The receiver geometry becomes a consequence of the converse.
- **Read** — [Stability](../science/stability.md).

### M29 A clicked port can be empty

- **Question** — How can a bound on dark clicks apply to a receiver that uses the entire click pattern?
- **Target** — Derive the survival factor and the one-arm parity penalty. Write the clicked-port series, explain how splitting bright ports and reducing spurious clicks can only help, and use the known photon number to identify the relevant coefficient.
- **Dependencies and connection** — M06, M09, M11, M13 and M20–M28. Column orthogonality controls the combined penalty from missed and extra counts. Restricting the total click count keeps the bound sharp even for slowly diverging exponents.
- **Read** — [Dark-click example](MIATTO_SAFARI_BOYD_BRIDGE.md#when-a-dark-click-changes-the-decision), [detector noise](../science/detector-noise.md) and [general converse](../science/noisy-converse.md).

### M30 The complete readout tradeoff

- **Question** — What can one conclude about implementing a parity readout with threshold detectors?
- **Target** — State the joint budget, efficiency and dark-probability conditions for bounded repetitions. Explain the optimal fanout width, the ideal critical constant and the unresolved noisy critical constant. Describe why the related photonic-cycle theorem tracks Fisher information and fans out every Fourier output.
- **Dependencies and connection** — M12–M29. Compare the number-resolving benchmark, the actual threshold decoder, and the arbitrary-receiver converse within one resource account.
- **Read** — [Model](../science/model.md), [construction](../science/construction.md), [critical window](../science/critical-window.md), [stability](../science/stability.md), [noisy tradeoff](../science/noisy-converse.md), and [cycle comparison](../science/cycle-comparison.md).
