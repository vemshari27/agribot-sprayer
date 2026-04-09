# DFM Notes — AgriBot Spray Arm

Design-for-Manufacture notes for FDM (FFF) 3D printing.
Printer reference: Bambu Lab X1C or Prusa MK4 (0.4 mm hardened nozzle for CF materials).

---

## General FDM Rules Applied

### 1. No overhangs > 45° without supports
- All parts designed with self-supporting geometry where possible
- Hinge knuckle bores: printed horizontally (bore axis = Y) so bore is self-supporting
- Manifold block internal channels: printed vertically so circular cross-sections are
  on the build plane (no drooping)
- Nozzle body: printed upside-down; funnel exits downward, no support needed

### 2. Minimum wall thickness
- Load-bearing walls: 2.0 mm minimum (≥ 4 perimeters at 0.45 mm extrusion width)
- Non-structural walls: 1.2 mm minimum
- Hinge knuckle walls: 3.0 mm minimum around bore

### 3. Hole sizing for press/slip/clearance fits
| Application | Nominal | Print dimension | Fit type |
|---|---|---|---|
| M3 heat-set insert | Ø4.7 mm | Ø4.8 mm (vertical bore) | Press (hot) |
| M4 heat-set insert | Ø5.8 mm | Ø5.9 mm (vertical bore) | Press (hot) |
| M5 heat-set insert | Ø6.8 mm | Ø6.9 mm (vertical bore) | Press (hot) |
| Ø4 mm hinge pin | Ø4.0 mm | Ø4.2 mm (horizontal bore) | Slip fit |
| 6 mm push-fit tube bore | Ø6.0 mm | Ø5.95 mm | Interference (push-fit collet handles) |
| Boom-to-hub slip joint | — | 0.3 mm total clearance | Loose slip for assembly |

### 4. Layer orientation for strength
- Boom arms: printed horizontally (long axis on bed) — loading is lateral bending;
  layer lines run along boom length for maximum tensile strength in the critical direction
- Mounting plate: flat on bed — M5 inserts pull perpendicular to layers (best pull-out)
- Mast: vertical — compressive load, orientation less critical; vertical also avoids
  support on interior channel
- Hinge knuckle: printed with hinge bore horizontal — pin shear loads layers in shear,
  acceptable; knuckle wall tensile loads are parallel to layers

### 5. Filament selection rationale
| Part | Material | Reason |
|---|---|---|
| Mounting plate | PETG-CF | High stiffness, UV stable, M5 insert retention |
| Vertical mast | PETG-CF | Column buckling resistance |
| Boom arms (inner + outer) | PETG-CF | Bending stiffness primary driver |
| Hinge knuckle | PETG-CF | Impact resistance at joint |
| Manifold block | PETG | Chemical compatibility with ag chemicals; no CF abrasion on fittings |
| Nozzle holders | PETG | Chemical compat; easy replacement |
| Hose guides / tip caps | PETG | Non-structural; save CF filament |

### 6. Fluid channel sealing
- Manifold block internal channels: 2.0 mm diameter, printed vertically
- All channel exits receive 6 mm push-fit fittings (Festo NPQM or equivalent)
- External surfaces at fitting seats printed at 100% infill for 3 layers to prevent
  micro-porosity weeping
- PTFE tape on all NPT-style threads; push-fit fittings are collet-based (no thread)

### 7. Part bed orientation summary
| Part | Bed orientation | Supports needed |
|---|---|---|
| Mounting plate | Flat (XY) | None |
| Vertical mast | Vertical (Z) | None (open-top tube) |
| Inner boom arm | On long side (Y axis along bed) | None |
| Outer boom arm | On long side (Y axis along bed) | None |
| Hinge knuckle | Knuckle bore horizontal | None if bore ≤ 20 mm span |
| Manifold block | Upright, channels vertical | None (self-supporting bores) |
| Nozzle holder | Inverted (nozzle exit down) | None |
| Hose guide clip | Flat | None |
| Boom tip cap | Open end down | None |

### 8. Max part dimensions (fits Prusa MK4 / 250×210 mm bed)
| Part | L × W (footprint on bed) |
|---|---|
| Mounting plate | 185 × 130 mm ✓ |
| Inner boom | 250 × 30 mm ✓ (just fits) |
| Outer boom | 200 × 25 mm ✓ |
| Hinge knuckle | 65 × 40 mm ✓ |
| Mast | 80 × 50 mm ✓ (printed vertically, small footprint) |
| Manifold block | 90 × 60 mm ✓ |
| Nozzle holder | 55 × 30 mm ✓ |

---

## Post-Processing

1. **Heat-set inserts** — install with soldering iron at 200–220°C; flush-mount or 0.5 mm
   recessed below surface to prevent pull-through
2. **Hinge bore** — light sanding with 320 grit if pin is tight; PTFE lubricant on pin
3. **Fluid channels** — flush with clean water before first use; inspect for partial blockage
4. **Exterior surfaces** — optional: UV-protective clear coat spray for PETG parts
5. **Boom mating faces** — light sanding to remove elephant's foot; ensures flush joint at hub
