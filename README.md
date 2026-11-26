# Wick-assisted thermosiphon cooling — CFD research repository

**Status:** engineering specification and component-benchmark scaffolding.
**Not yet validated:** complete CPU-to-ambient thermosiphon simulation.

## How we got here

The project investigates passive-first, wick-assisted, two-phase cooling for an approximately 500 W heat source. The concept includes an evaporator, vapor transport, an external condenser, and gravity-assisted liquid return. Electrically driven electrohydrodynamic (EHD) assistance, if investigated, remains a separate and electrically isolated subsystem.

The repository is separate from `explainer-chat-repo`. Its local API listens on loopback port 8766 by default and does not reuse the other project's port 8765 or its SQLite database.

## Where we are

1. Analytical screening establishes first-order mass and heat-flow requirements.
2. An OpenFOAM wall-boiling tutorial may be run as a component-level benchmark if the required solver and tutorial are installed.
3. A full-system geometry, porous-wick model, and boundary-condition specification are documented separately.
4. The complete system case remains blocked until required measured inputs are supplied.
5. The Pages site is a static project dashboard. Its local API connection is optional and requires an explicit user action.

## How to use

### Engineering documents

- `docs/ENGINEERING_MODEL.md` — system physics and modelling decisions.
- `docs/SYSTEM_CASE_SPEC.md` — complete-system geometry and boundary conditions.
- `docs/NUMERICAL_METHOD.md` — solver choice, mesh, discretisation, and convergence.
- `docs/VALIDATION_PLAN.md` — verification, validation, uncertainty, and acceptance gates.
- `config/system_inputs.yaml` — required geometry and operating inputs.
- `config/water_reference.yaml` — approximate screening properties and provenance.
- `config/mesh_plan.yaml` — mesh and independence study.

### Local API

```bash
python3 backend/server.py
```

The service binds to `127.0.0.1:8766` by default.

- `GET /health`
- `GET /screening?heat_w=500&latent_heat_j_kg=2358000`

The screening API performs a transparent latent-heat mass-flow calculation. It is not a CFD solver.

### Docker

```bash
docker compose config
docker compose build
docker compose up -d
```

The published host port is loopback-only. Set `WICK_CFD_HOST_PORT` to change it.

### OpenFOAM

```bash
python3 tools/run_openfoam_benchmark.py
```

The runner searches the currently sourced OpenFOAM environment for the official `wallBoiling1D_2phase` tutorial. It copies the tutorial into this repository before running it. The benchmark is not the full thermosiphon geometry.

## Screening calculation

For a nominal 500 W thermal load and a screening latent heat of 2.358 MJ/kg:

\[
\dot m = \frac{Q}{h_{fg}}
       \approx 2.12\times10^{-4}\ {\rm kg/s}
\]

This is approximately 0.764 kg/h. The corresponding liquid volumetric return rate is approximately 13 mL/min if saturated-liquid density is taken as about 983 kg/m³. These are ideal latent-heat screening values; sensible heating, heat losses, non-condensable gases, entrainment, pressure drop, and transient operation are not included.

## Safety boundary

A water system operating near 60 °C saturation is near 20 kPa absolute pressure. This is a substantial vacuum differential relative to atmosphere. Do not fabricate or operate an unqualified vessel, window, fitting, hose, or seal as a vacuum/pressure boundary. Use appropriately rated components, independent over-temperature protection, pressure/vacuum instrumentation, and a qualified design review. Do not heat a sealed improvised vessel.

## Source references

- OpenFOAM wall-boiling boundary condition: https://doc.openfoam.com/2312/tools/processing/boundary-conditions/rtm/derived/multiphase/alphatWallBoilingWallFunction/
- OpenFOAM multiphase heat-flux condition: https://doc.openfoam.com/2312/tools/processing/boundary-conditions/rtm/derived/multiphase/fixedMultiPhaseHeatFlux/
- OpenFOAM standard solvers: https://www.openfoam.com/documentation/user-guide/a-reference/a.1-standard-solvers
- IAPWS-IF97 release: https://www.iapws.org/relguide/IF97-Rev.html
- NIST Chemistry WebBook — water: https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=4
- GitHub Pages custom workflows: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
- Docker Compose documentation: https://docs.docker.com/compose/
