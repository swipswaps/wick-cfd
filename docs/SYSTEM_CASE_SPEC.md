# Full-system CFD case specification

**Status: BLOCKED — measured design inputs are incomplete.**
This is a specification, not a runnable full-system OpenFOAM case.

## 1. Required geometry

All dimensions must be measured from the actual design or supplied as explicit design decisions. No dimensions are fabricated in this repository.

| Region/component | Required input | Current status |
|---|---|---|
| Evaporator | Internal length, width, height, wall thickness | REQUIRED |
| Heated surface | Area, material, roughness, heat-flux distribution | REQUIRED |
| Wick | Thickness, coverage, pore distribution, porosity | REQUIRED |
| Wick porous properties | Permeability tensor and Forchheimer coefficient | REQUIRED |
| Vapor riser | Length, internal diameter, bends, fittings | REQUIRED |
| Condenser | Tube/channel geometry, wall thickness, fin geometry | REQUIRED |
| Condenser sink | Air/water inlet state, flow rate, fan/pump curve | REQUIRED |
| Liquid return | Length, internal diameter, elevation, fittings | REQUIRED |
| Reservoir/accumulator | Volume, fill fraction, interface/connection geometry | REQUIRED |
| Insulation | Material, thickness, external heat-loss boundary | REQUIRED |
| Assembly | Orientation, gravity vector, expansion allowances | REQUIRED |

## 2. Required operating data

- Working-fluid purity and dissolved/non-condensable gas control.
- Initial fill mass and fill fraction.
- Initial system pressure and evacuation procedure.
- Heater power profile and measured wall-temperature distribution.
- Condenser inlet temperature and measured mass/volume flow.
- Ambient temperature, pressure, and humidity.
- Startup, steady-state, load-step, and shutdown sequences.
- Measured evaporator, vapor, condenser, and return-line temperatures.
- Pressure measurements at evaporator, vapor line, condenser, and return line.

## 3. Region decomposition

The intended model contains:

1. Liquid/vapor evaporator volume.
2. Wick porous region coupled to the liquid phase.
3. Vapor transport volume.
4. Condenser volume and wall.
5. Liquid return volume.
6. Solid walls for conjugate heat transfer where required.
7. External heat-rejection region or an experimentally calibrated thermal boundary.

The final topology must preserve the actual connections and elevations. A single rectangular channel is not an acceptable substitute for the system.

## 4. Boundary-condition specification

| Boundary | Required physical condition | Data required |
|---|---|---|
| Heater wall | Measured heat flux OR measured wall temperature; do not prescribe both independently | Calibrated heater power and wall sensors |
| Evaporator liquid inventory | Initial phase fraction/fill mass and thermodynamic state | Fill mass, initial pressure and temperature |
| Vapor outlet/riser | Internal connection; no artificial atmospheric outlet | Geometry and pressure-loss characterization |
| Condenser wall | Conjugate heat transfer OR calibrated external heat-transfer coefficient/ambient state | Wall construction and sink-side data |
| Condenser phase change | Verified condensation mass/energy transfer model | Model validation and local state |
| Liquid return | Internal return path with gravity and actual elevation | Geometry and orientation |
| External insulated walls | Adiabatic only where insulation test supports it; otherwise measured heat-loss condition | Insulation and calorimetry |
| Wick | Porous resistance plus capillary/wetting model where supported | Measured permeability, porosity, contact angle |
| Symmetry/periodic | Only if geometry and flow are demonstrably symmetric/periodic | Geometric and physical justification |

## 5. Initial and operating conditions

Do not assign an arbitrary pressure or vapor fraction merely to make a solver start. Derive initial pressure from measured charge temperature and fill condition. Derive phase inventory from measured charge mass and actual internal volume. Document non-condensable gas handling.

## 6. Full-case readiness gate

The full-system case may be generated only when all required geometry, material, porous-medium, and boundary inputs have values with units and provenance. Each value must be classified as:

- measured,
- manufacturer-specified,
- independently calculated,
- or an explicitly approved design assumption.

Unknown values remain unknown. A solver that converges on guessed inputs does not establish predictive validity.
