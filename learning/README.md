# Learn NOON threshold readout

A source supplies one of two optical states with the same known photon number. The lab can mix the paths and register which output modes clicked. The learning route explains how those clicks reveal the relative sign and why the number of available detector modes sets the shot cost.

Start with the [source bridge and three-photon example](MIATTO_SAFARI_BOYD_BRIDGE.md). It connects the balanced multiplexing calculation of Filippo M. Miatto, Akbar Safari, and Robert W. Boyd to a receiver that spreads just one output arm. The [shared Fourier reading](KOTOWSKI_BRIDGE.md) links the NOON parity benchmark to the occupation score of a photonic cycle. Then use the [30-milestone map](MILESTONES.md) to follow the construction, the general bounds, and the sharp result.

| To understand | Read |
|---|---|
| What the source, apparatus, and score are allowed to do | [Model](../science/model.md) |
| How to build the receiver and decide the sign | [Construction](../science/construction.md) |
| Why other static passive receivers face the same detector scaling | [Uniform bounds](../science/uniform-bounds.md) |
| How the constant and the optimal architecture emerge | [Critical window](../science/critical-window.md) and [stability](../science/stability.md) |
| How dark clicks change the useful splitter width | [Worked example](MIATTO_SAFARI_BOYD_BRIDGE.md#when-a-dark-click-changes-the-decision), [detector noise](../science/detector-noise.md) and [optimal noisy readout](../science/noisy-converse.md) |
| How threshold collision bounds extend to photonic cycles | [Shared Fourier reading](KOTOWSKI_BRIDGE.md) and [cycle comparison](../science/cycle-comparison.md) |
| How to check the finite calculations | [Verification](../verification/README.md) |

## Using both click counts to correct parity

Suppose the detector registers one more click than the total number of supplied photons. Which arm is more likely to have generated the extra click? Work out the score for a one-click deficit as well.

[Work through the argument](../science/two-arms.md) · [Check a finite case](../verification/check_two_arms.py)
