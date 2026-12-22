<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Runbooks and examples behind design optimisation (Runbook 10/35/58/59/61/62/65/73/80/81)

Links in the [shapes-and-experiments guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/designing-shapes-and-experiments.md).

- **Runbook 73 drone sizing**, 2.5 kg drone, catapult launch 15 m/s at sea
  level, longest flight at 3 km / 25 m/s with 800 g payload. Six optimised
  parameters only: span and mean chord (`Real`); tip profile, root profile,
  propeller type, motor type (`Alphanumeric` catalogue selection). Taper
  fixed at ½, winglets fitted. Sub-models: mass, aerodynamics, propulsion,
  typical mission. Compare consumption/payload/speed/autonomy/radius.
- **Runbook 81 aircraft wing**, optimal wing design (same pattern, wing scale).
- **Runbook 59 helicopter rotor blade shape**, blade-form optimisation.
- **Runbook 58 3D-printed motor set**, joint optimisation with additive-
  manufacturing conception.
- **Runbook 35 emergency landing trajectory**, trajectory parameters as
  variables, runway-reach feasibility as cell inequalities, after engine
  loss.
- **Runbook 61, Les plans d'expériences (design of experiments)**, global-optimisation planning then
  resolution of experiments. **Runbook 62 mixture DOE**, maximise determinant
  of the Fisher information matrix (inverse covariance) to minimise
  estimator variance: design points are the variables. **Runbook 65 explosive
  formulation** by DOE. No DOE wizard is documented in the manuals; the
  response/information model is the operator's workbook calculation.
- **Runbook 10 worst-case magnetic sensor**, precision/worst-case bounding
  before optimisation (HMC1501-class magnetoresistive position sensor).
- **Runbook 80 Earth temperature at century end**, listed Runbook; model internals
  TODO / Unverified in source (title-level only in this audit).
