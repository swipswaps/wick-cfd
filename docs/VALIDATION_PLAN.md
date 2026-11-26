# Verification, validation, and experimental plan

## Stage 0 — safety and instrumentation

Before heating:

- Confirm vessel, fittings, hoses, seals, windows, and penetrations have documented external-pressure/vacuum ratings.
- Confirm an independent over-temperature cutout and a safe loss-of-power state.
- Install calibrated pressure and temperature sensors.
- Confirm pressure sensor ranges include the intended absolute-pressure range.
- Verify leak integrity using an appropriate safe procedure.
- Do not operate an improvised unqualified pressure/vacuum vessel.

## Stage 1 — passive thermal baseline

Use a controlled electrical heater emulator rather than a CPU. Begin at low power and increase in documented steps. Record heater voltage/current, true electrical power, all temperatures, absolute pressure, ambient conditions, condenser sink flow, and condensate inventory/return.

The nominal 500 W point is a target, not a mandatory first test. Test lower loads first and stop on unstable pressure, dryout, abnormal wall temperature, leakage, or loss of liquid inventory.

## Stage 2 — component characterization

Measure separately:

- heater-to-evaporator thermal resistance,
- wick wetting and capillary rise,
- wick permeability and pressure loss,
- vapor-line pressure loss,
- condenser UA versus sink flow,
- liquid-return pressure loss,
- system heat leak,
- startup and shutdown behavior.

## Stage 3 — CFD verification

- Validate mesh quality.
- Run three mesh levels.
- Run at least two time-step levels for transient cases.
- Check conservation.
- Confirm solver-specific residual behavior.
- Archive all dictionaries and logs.

## Stage 4 — experimental validation

Compare predictions with independent measurements of:

- evaporator wall superheat,
- pressure distribution,
- vapor generation/condensate rate,
- condenser heat rejection,
- liquid inventory and return,
- transient response to load steps.

Include sensor calibration uncertainty, repeatability, and uncertainty propagation. A fit to one operating point is calibration, not independent validation.

## Stage 5 — EHD investigation

Only after passive operation is characterized, test EHD as a separate controlled experiment. Establish electrical isolation, current limits, electrode temperature, leakage current, and fluid compatibility. Compare EHD-on and EHD-off at matched thermal and hydraulic boundary conditions. Report net system benefit after accounting for electrical input and safety constraints.

## Acceptance

A result is not called validated unless independent measurements, uncertainty bounds, numerical verification, and conservation checks support that claim.
