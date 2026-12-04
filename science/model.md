# Optical readout model

## Supplied state and allowed measurements

A source supplies independent copies of one of two states with equal prior probabilities. Both arms use the same internal optical mode, and the exact photon number N is known. The two hypotheses are the plus and minus values of the real coherence in the span of the two input Fock states.

```math
|\psi_\pm\rangle = \frac{|N,0\rangle \pm |0,N\rangle}{\sqrt{2}}.
```

The receiver may add vacuum inputs, apply one lossless passive interferometer, and read an ideal on/off detector on every output mode. A detector produces one bit indicating whether its mode contains a photon. There are at most M such output modes, including inactive ones if a smaller receiver is embedded in a larger one. All bits, including the all-click or no-click cases whenever allowed, can be used. Classical settings may be chosen using earlier copies' records. A shot uses one fresh copy and one interferometer with no optical feedback during that shot. Detector inefficiency and false clicks appear only in the separate [noise model](detector-noise.md).

The task is binary phase discrimination, with an assumed calibrated relative path phase. A fixed error target below one half, such as one third, defines the shot cost. A photon-number-resolving benchmark uses only a balanced two-port mixer: the plus and minus states then occupy opposite number-parity sectors in either one specified arm, so an exact count in that arm determines the sign on every copy.

## The signed occupancy law

Let u and v be the interferometer columns for the two occupied inputs. They have unit Euclidean norm and are orthogonal. Write the overlap of their entries as follows.

```math
z_j=\overline{u_j}v_j,\qquad W=\sum_j |z_j|\le 1,\qquad \sum_j z_j=0.
```

For a full number record with occupancies summing to N, its off-diagonal number-basis contribution is its multinomial coefficient times the product of each overlap raised to the corresponding occupancy. Summing these terms over number records with the same support C gives the complex coefficient A(C). The inclusion–exclusion form of the same sum is useful for small systems.

```math
A(C)=
\sum_{\operatorname{supp}(n)=C}\frac{N!}{\prod_j n_j!}\prod_j z_j^{n_j}
=\sum_{T\subseteq C}(-1)^{|C|-|T|}\left(\sum_{j\in T}z_j\right)^N .
```

The diagonal term a(C) is the average click law of the two definite-arm Fock states. If the relative phase between the two amplitudes is φ, the click probability is a(C) plus the real part of the corresponding phase-twisted coefficient. The Cauchy–Schwarz inequality applied to the two projected optical states gives the positivity bound.

```math
P_\phi(C)=a(C)+\operatorname{Re}\!\left(e^{i\phi} A(C)\right),\qquad |A(C)|\le a(C).
```

For the sign pair at φ equal to zero and π, the two click laws have total variation distance V for this interferometer. Let V_N(M) denote its supremum over the allowed interferometers.

```math
V=\frac12\sum_C |P_+(C)-P_-(C)|=\sum_C\left|\operatorname{Re} A(C)\right|.
```

The success probability with equal priors is (1+V)/2, using the more likely sign for the observed pattern.

## A classical representation of the phase

For W positive, define a probability law and phase on the ports by p_j = |z_j|/W and ξ_j = z_j/|z_j| on positive-weight ports. Zero-weight ports can be omitted from this representation. Let L_1 through L_N be iid draws from p, let S be their occupied support, and let Y be the product of the phases of all N draws. Then

```math
\mathbb E_p[\xi]=0,\qquad
A(C)=W^N\Pr_p(S=C)\,\mathbb E_p[Y\mid S=C],\qquad
Y=\prod_{i=1}^N\xi_{L_i}.
```

This is a signed-amplitude identity. The law p need not equal the physical click distribution. The unobserved draws are a mathematical representation of the N-photon multinomial sum. Their conditional phases quantify the coherence lost when only the support is recorded.

| Quantity | Interpretation |
| --- | --- |
| $W^N$ | Initial cross-weight of the two columns in the number record |
| $\mathbb E_p[Y\mid S]$ | Interference remaining after number records with the same clicks are combined |
| $V_N(M)$ | Highest single-shot total variation over receivers with at most M ports |

See [uniform bounds](uniform-bounds.md) for the detector and copy tradeoff and [critical-window proof](critical-window.md) for the sharp limit.
