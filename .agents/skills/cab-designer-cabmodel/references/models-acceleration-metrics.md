<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Models, acceleration laws and metrics (Cabmodel Manual FR §§1–2, annex)

## Reliability laws and direct metrics (§1.2.1)

Weibull 2P/3P, Exponential, Lognormal, Normal, Birnbaum-Saunders. Documented
direct metrics (formulas as text in the manual):

| Metric | Weibull 2P/3P | Exponential | Lognormal | Normal | Birnbaum-Saunders |
| --- | --- | --- | --- | --- | --- |
| B10 (`R=0.90`) | `γ + η·(−ln 0.90)^(1/β)` | `−ln(0.90)/λ` | `exp(μ − 1.28155σ)` | `μ − 1.28155σ` | `β·[(−1.28155α + √((1.28155α)²+4))/2]²` |
| B50 (`R=0.50`) | `γ + η·(−ln 0.50)^(1/β)` | `−ln(0.50)/λ` | `exp(μ)` | `μ` | `β` |
| MTTF | `γ + η·Γ(1+1/β)` | `1/λ` | `exp(μ + σ²/2)` | `μ` | `β(1 + α²/2)` |

## Degradation processes (§§1.2.2–1.2.4)

Inverse Gaussian (strictly monotone wear), Gamma (strictly monotone,
`ΔZ ≥ 0`), Wiener (local reversibility/measurement noise), Variance Gamma
(jumps + heavy tails by subordinating Brownian motion with drift by a Gamma
process). Time scaling: stationary, power law (sub-/super-linear kinetics),
or neural non-parametric (`1→3→2` for Gamma/Wiener rate-and-exponent
inference; `1→H→4` for variance Gamma). Degradation→reliability via first
passage of the user threshold: Gamma marginal CDF, Wiener/neural Monte Carlo
with 1500 replicates, inverse-Gaussian closed form; MRE by numerical
integration of reliability; equivalent Weibull by least squares.

Selection guide (§1.4), condensed: exponential = constant rate/stabilised
electronics; Weibull 2P = fatigue/ageing; 3P = guaranteed minimum life;
Birnbaum-Saunders = cyclic microcracks; lognormal = multiplicative
degradation/electromigration/corrosion; inverse Gaussian = strict monotone
wear; Gamma = irreversible abrasive wear; Wiener = noisy trajectories;
variance Gamma = shocks; neural nets = complex kinetics without a simple
analytic equation.

## Acceleration library (§1.3, equivalence by cumulative equivalent time)

Arrhenius (continuous thermal ageing; activation energy, Boltzmann constant);
Norris-Landzberg (solder thermomechanical fatigue; Coffin-Manson amplitude
and frequency exponents) and its ramp-rate variant; Peck (humidity +
temperature); Basquin (mechanical/vibratory stress); generalised Eyring
(non-thermal stress coupled to thermal activation); pure Coffin-Manson.
Combined independent mechanisms multiply their unit factors. Exact formulae
and parameter ranges are equation objects, TODO / Unverified in source.

## Neural metamodels (§1.6)

0 hidden layers (generalised linear regression), 1 layer (universal
approximator), 2 layers (hierarchical/threshold effects), sized
`1→H→4`-style as documented per use; activations by code: 1 logistic sigmoid
bounded (0,1), 2 hyperbolic tangent, 3 ReLU, 4 linear/identity (normally the
output). Weights/biases fit by least squares (SSE minimisation); the global
parameter vector is transferred into `DATA` for the `AlgoG` genetic solver,
no explicit back-propagation. Evaluation function: `RN_Predict`.

## Annex examples (as documented; numeric values are equation objects)

Accelerated thermal-ageing test of 20 electromechanical actuators with
right censoring fitted by Weibull 3P + Arrhenius; solder thermal cycling
fitted by non-stationary Gamma + Norris-Landzberg (strictly monotone
profile); field-return brake/pad wear on 15 vehicles/aircraft fitted by
Wiener + Arrhenius (quasi-monotone, 3.2 % negative increments, max recoil
0.02 mm) yielding a documented MRE of 3,450 h at the stated wear limit,
treat the 3,450 h figure as that example's result, not a default.
