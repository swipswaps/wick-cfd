# Engineering model and first-principles screening

## 1. System definition

The candidate architecture is a passive-first water thermosiphon:

1. A heated evaporator receives heat from a controlled thermal source.
2. A wetted wick distributes liquid over the evaporator surface.
3. Vapor leaves through a dedicated vapor path.
4. An external condenser rejects heat to a measured ambient sink.
5. Condensate returns by gravity through a liquid return path.
6. An optional EHD experiment is isolated from the primary water loop and is not assumed to improve performance until measured.

The nominal design point used for initial sizing is 500 W. This is a design target, not a verified operating point.

## 2. Thermodynamic state

For pure water, saturation temperature and saturation pressure are coupled. Approximate reference values:

| Saturation temperature | Saturation pressure, absolute |
|---:|---:|
| 50 °C | 12.35 kPa |
| 60 °C | 19.95 kPa |

At approximately 60 °C, the latent heat of vaporization is approximately 2.358 MJ/kg. Use IAPWS-IF97 or a validated property library for final calculations; do not extrapolate the rounded values in this document.

A 60 °C water loop is therefore a vacuum-system design problem. Atmospheric pressure outside the vessel is approximately 101 kPa, so the pressure differential is approximately 81 kPa. Vessel buckling and external-pressure ratings can govern even when the internal pressure is low.

## 3. Latent-heat flow requirement

For steady latent-only transfer:

\[
\dot m_v = \frac{Q}{h_{fg}}
\]

At 500 W and 2.358 MJ/kg:

- Mass flow: approximately 0.000212 kg/s.
- Mass flow: approximately 0.764 kg/h.
- Liquid return: approximately 12.9 mL/min using 983 kg/m³ as an approximate saturated-liquid density.

This is a lower-order screening estimate. The full energy balance must include sensible heating, subcooling, heat leak, startup, shutdown, and transient energy storage.

## 4. Evaporator and wick

The evaporator model must resolve or parameterize:

- Applied heat flux or measured wall temperature.
- Wall superheat relative to local saturation temperature.
- Nucleate boiling onset and nucleation-site density.
- Bubble departure diameter and frequency.
- Dryout and critical heat-flux margin.
- Wick saturation, permeability, porosity, pore-radius distribution, and contact angle.
- Darcy and, where required, Forchheimer pressure losses through the wick.

A first-order capillary pressure estimate is:

\[
\Delta p_{cap} = \frac{2\sigma\cos\theta}{r_{eff}}
\]

This expression is not a wick design calculation by itself. The available capillary head must exceed liquid-line, porous-medium, gravity, and local losses while maintaining adequate liquid inventory. The effective pore radius and contact angle must be measured for the actual wick/fluid/surface combination.

A wick can improve liquid distribution but can also impose a substantial hydraulic penalty. Compare a gravity-return baseline against the wick configuration; do not assume the wick is beneficial.

## 5. Vapor transport and condenser

The vapor line must be sized from the actual vapor mass flow, pressure, temperature, and allowable pressure loss. The low vapor density near 20 kPa absolute makes volumetric flow much larger than liquid volumetric flow. A small vapor line can therefore dominate pressure loss and destabilize the evaporator.

The condenser must be sized using a coupled thermal resistance model:

\[
Q = UA\Delta T_{lm}
\]

The overall conductance \(UA\) must include internal condensation, tube/wall conduction, contact resistance, and external convection. A preliminary 750 W heat-rejection target is a 50% margin over 500 W nominal load, not proof of adequate capacity.

For an air-side 10 K temperature rise, a 750 W rejection target implies approximately 132 CFM using air density 1.2 kg/m³ and heat capacity 1005 J/(kg K). This is an ideal energy balance, not a fan selection; actual airflow must account for pressure drop, fin efficiency, bypass, and fan curves.

## 6. Model hierarchy

### Level A — analytical screening

Use property tables and hand calculations for energy, pressure, capillary, and hydraulic budgets. This is not CFD.

### Level B — wall-boiling component benchmark

Use an installed OpenFOAM wall-boiling tutorial, where available, to exercise its documented wall-boiling and Eulerian multiphase models. Preserve the original tutorial dictionaries and record the OpenFOAM version. This is not the complete cooling loop.

### Level C — full-system engineering case

Build geometry and regions for evaporator, vapor riser, condenser, liquid return, and porous wick. This case is blocked until measured geometry, porous properties, and thermal boundary conditions are provided.

### Level D — validated prediction

A solver run is not validation. Validation requires independent experimental measurements, uncertainty analysis, mesh/time-step studies, and agreement with measured mass, energy, pressure, and temperature data.

## 7. Solver-model selection

The documented `reactingTwoPhaseEulerFoam` solver supports two compressible Eulerian phases with shared pressure and separate phase properties and transfer models. It is a candidate for dispersed two-phase regimes and the supplied wall-boiling benchmark.

It is not automatically appropriate for a large continuous vapor core, a stratified return, or a resolved liquid-vapor interface. If the intended flow regime is interface-dominated, a volume-of-fluid (VOF) formulation with a verified evaporation/condensation model may be more appropriate. Solver choice must follow the physical regime and the installed release's available models.

The OpenFOAM `alphatWallBoilingWallFunction` documentation describes a wall-boiling treatment with nucleation-site density, bubble departure frequency, and bubble departure diameter submodels. Its documented regimes include subcooled nucleate boiling, transition boiling, and film boiling. The exact implementation and compatibility must be checked against the installed release.

## 8. EHD boundary

EHD is not included in the baseline energy or mass-flow model. Any EHD study must define electrode geometry, electric field, dielectric strength, current limit, electrical isolation, leakage paths, and measured incremental heat-transfer benefit. Do not put high voltage in contact with an accessible water circuit. Establish passive baseline performance first.
