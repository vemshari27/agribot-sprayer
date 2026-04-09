# Requirements — AgriBot Spray Arm

## Platform Reference

| Parameter | Value | Source |
|---|---|---|
| Robot | Unitree Go1 (or equivalent 12 kg quadruped) | Unitree datasheet |
| Body length | 598 mm | Measured |
| Body width | 290 mm | Measured |
| Body height (belly) | 100 mm from ground at standing posture | Measured |
| Standing height (back) | ~450 mm above ground | Measured |
| Top rail area (usable) | ~500 mm × 250 mm | Measured |
| Top rail fastener pattern | 4× M5×0.8, ~170 mm × 100 mm BCD | Measured |
| Payload capacity (top) | 5 kg | Unitree datasheet |
| Max leg swing envelope | ±145 mm lateral from body edge | Kinematic model |
| Gait-induced vibration | 5–25 Hz, ~0.3 g lateral | Field estimate |

## Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | Spray arm shall deliver fluid to 5 flat-fan nozzles in a planar array |
| FR-02 | Nozzle array shall span ≥ 800 mm working width at nominal spray height |
| FR-03 | Spray height shall be 500–600 mm above ground at Go1 standing posture |
| FR-04 | Subsystem shall fold to ≤ 320 mm width for transport and narrow-row travel |
| FR-05 | Fluid path shall be serviceable (nozzle tips replaceable) without tools in < 5 min |
| FR-06 | Assembly shall accept 6 mm OD agricultural tubing from an external pump |
| FR-07 | Mounting shall use only the four existing M5 dorsal inserts on the Go1 top rail |

## Non-Functional Requirements

| ID | Requirement |
|---|---|
| NR-01 | Total subsystem mass ≤ 600 g |
| NR-02 | COM shift ≤ 20 mm from robot geometric center in any direction |
| NR-03 | All structural parts 3D-printable on a 250×210 mm build plate (Prusa MK4 bed) |
| NR-04 | No part shall require multi-material or embedded metal inserts except heat-set nuts |
| NR-05 | Design shall not require machined or laser-cut parts (portfolio constraint: FDM-only) |
| NR-06 | Boom shall not enter leg swing envelope at any posture within normal gait cycle |
| NR-07 | All fluid joints shall be rated ≥ 3 bar (push-fit fittings standard) |

## Out of Scope

- Pump, motor, battery, wiring, valves, flow sensors
- Control software or actuation for boom deployment
- Custom nozzle tip geometry (standard TeeJet TP110 family assumed)
- Environmental sealing of robot body (Go1 IP53 rating maintained separately)
