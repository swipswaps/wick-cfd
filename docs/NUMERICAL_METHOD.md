# Numerical method, mesh, and convergence specification

## 1. Solver selection gate

The component benchmark uses the installed OpenFOAM wall-boiling tutorial and its own solver configuration. The candidate solver is `reactingTwoPhaseEulerFoam` where the installed tutorial confirms that choice.

For the complete system, solver selection is conditional:

- Eulerian two-fluid model for dispersed phase regimes where its assumptions are defensible.
- VOF/interface-resolving model for a continuous vapor core or stratified/slug interface, but only with a verified phase-change formulation.
- Conjugate heat transfer where wall and condenser solid temperatures materially affect heat flow.
- Porous resistance and capillary treatment for the wick, using measured coefficients.

Do not substitute `simpleFoam`: it is a steady incompressible single-phase solver and does not model the required boiling/condensation physics.

## 2. Mesh topology

The complete mesh must separately resolve:

- evaporator heated wall and near-wall boiling region,
- wick thickness and porous interfaces,
- vapor riser bends and contractions,
- condenser passages and phase-change wall,
- liquid return and junctions,
- thin solid walls where conjugate heat transfer is modelled.

Use boundary-layer/prism refinement only where it is compatible with the selected near-wall model. The wall-normal first-cell height and \(y^+\) target must be derived from the chosen turbulence and wall treatment. Do not apply a generic \(y^+\) target to a wall-boiling model without checking its formulation.

## 3. Mesh-independence programme

Create at least three systematically refined meshes. Use a refinement ratio near 1.5 where geometry permits and preserve comparable topology and quality. Record:

- total cells and cells by region,
- minimum/maximum cell volume,
- non-orthogonality,
- skewness,
- aspect ratio,
- wall-normal resolution,
- interface/phase-front resolution.

Compare heat-transfer rate, evaporator wall superheat, vapor mass flow, pressure drop, condenser duty, and liquid inventory. Use a Grid Convergence Index (GCI) or another documented discretization-uncertainty method. A proposed acceptance target is less than 2% change in the principal integral outputs between the two finest meshes; tighten this where design margins are small.

## 4. Time-step control

For transient two-phase calculations, select the time step from local Courant numbers and phase/interface motion. Begin conservatively with maximum Courant number no greater than 0.5; use a stricter value near 0.25 for a sharply resolved interface until demonstrated stable. Report maximum and mean Courant numbers every time step. Perform a time-step refinement study; do not infer temporal independence from a stable residual alone.

## 5. Linear and nonlinear convergence

The following are proposed screening gates, not universal OpenFOAM defaults:

- Normalized equation residuals should reach the selected solver-specific tolerances, initially targeting \(10^{-5}\) or lower for principal flow/pressure/phase equations.
- Energy residuals should be monitored independently and should reach the selected tolerance without sustained drift.
- Residuals must not merely spike and then be hidden by averaging.
- Key integral outputs should vary by less than 0.5% over at least ten characteristic flow-through times after the initial transient, where a statistically steady state is physically expected.
- For inherently unsteady boiling, report time-averaged values, RMS fluctuations, and confidence intervals over a sufficiently long stationary sampling window instead of demanding a false steady state.

## 6. Conservation checks

For each accepted run:

- Global mass imbalance target: less than 1% of through-flow over the reporting window.
- Global energy imbalance target: less than 2% of applied heat over the reporting window.
- Account for stored energy during transients.
- Compare evaporator heat input with condenser rejection plus measured/estimated heat losses and transient storage.
- Compare vapor generation with condensate return, inventory change, and any measured carryover.

These are proposed project acceptance gates. Tighten them where the uncertainty budget or safety margin requires it.

## 7. Mesh quality and solver health

`checkMesh` must report a valid mesh. Record all warnings, mesh statistics, solver version, compiler/build metadata where available, dictionaries, and complete solver logs. A zero process return code alone is insufficient evidence.

## 8. Reporting rule

Every run must be classified as one of:

- not run,
- failed setup,
- completed but convergence not established,
- numerically converged but not mesh/time-step independent,
- numerically verified,
- experimentally validated.

A solver's `End` marker only means the solver reached its configured end condition. It does not prove convergence, conservation, mesh independence, or physical validity.
