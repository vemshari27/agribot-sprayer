# Structural Analysis — AgriBot Spray Arm

## Coordinate System
- X: robot forward (positive)
- Y: robot left (positive)
- Z: vertical up (positive)
- Origin: robot geometric center at top-rail surface

---

## 1. Boom Bending — Worst-Case Tip Load

### Scenario
Outer boom tip catches a crop row obstacle. Assume 15 N lateral tip load (conservative
for a 12 kg robot operating at walking pace in canopy contact).

### Model
Outer boom treated as cantilever beam, fixed at hinge, loaded at tip.

```
Length L = 200 mm = 0.200 m
Load F = 15 N (lateral, -Y)
Section: hollow rectangular 22×14 mm OD, 2 mm wall (FDM PETG-CF, 4 walls)
  b = 22 mm, h = 14 mm, t = 2 mm
```

### Section Properties (hollow rectangle)
```
I_z = (b×h³ - b_i×h_i³) / 12
    = (22×14³ - 18×10³) / 12
    = (60368 - 18000) / 12
    = 3531 mm⁴

where b_i = 22-2×2 = 18 mm, h_i = 14-2×2 = 10 mm
```

### Bending Stress at Root
```
M = F × L = 15 × 200 = 3000 N·mm
c = h/2 = 7 mm
σ = M×c / I = 3000×7 / 3531 = 5.94 MPa
```

### Material Strength (PETG-CF, FDM, conservative transverse-to-layer)
```
σ_yield ≈ 40 MPa (conservative FDM transverse, Bambu PETG-CF datasheet)
Safety factor = 40 / 5.94 ≈ 6.7  ✓ (target SF ≥ 3)
```

### Tip Deflection
```
E_PETG-CF (FDM) ≈ 3.5 GPa (conservative, transverse to print direction)
δ = F×L³ / (3×E×I)
  = 15×200³ / (3×3500×3531)
  = 15×8,000,000 / 37,075,500
  = 3.23 mm
```
Acceptable for agricultural spray — nozzle pointing error from 3 mm deflection at
200 mm from hinge is < 1°.

---

## 2. Hinge Pin Shear

### Scenario
Same 15 N tip load transferred through hinge mechanism as a shear load on Ø4 pin.
Worst case: double shear (pin bears on two outer knuckles).

```
F = 15 N (plus bending couple ≈ 20 N estimated)
Pin diameter d = 4 mm, A = π×(4²)/4 = 12.57 mm²
Material: 304 stainless, τ_yield = 207 MPa
Double shear area = 2 × 12.57 = 25.13 mm²
τ = 35 / 25.13 = 1.39 MPa
SF = 207 / 1.39 ≈ 149  ✓ (pin is massively oversized — drives toward minimum
                           printable hinge knuckle geometry, not pin strength)
```

---

## 3. Mounting Plate Pullout

### Scenario
Worst-case vertical shock load during robot fall or hard landing. Assume 5g shock,
applied to 575 g spray arm = 28.2 N.

Four M5 screws into blind inserts. M5 heat-set insert in PETG-CF, pull-out strength
≈ 500 N per insert (measured in literature for Voron-style heat-set patterns).

```
Total pull-out capacity = 4 × 500 = 2000 N
Applied load = 28.2 N
SF = 2000 / 28.2 ≈ 70  ✓
```

---

## 4. FMEA Summary Table

| # | Component | Failure Mode | Effect | Severity (1-5) | Likelihood (1-5) | RPN | Mitigation |
|---|---|---|---|---|---|---|---|
| 1 | Outer boom | Fatigue crack at hinge root | Boom drops, nozzle lost | 4 | 2 | 8 | 8 mm fillet, 4-wall CF-PETG, SF=6.7 |
| 2 | Hinge pin | Bending yield | Boom locks/breaks | 3 | 1 | 3 | Ø4 SS pin, SF≈149 |
| 3 | Hinge knuckle | Shear at thin wall | Boom loose, misaligned | 3 | 2 | 6 | 3 mm min wall on knuckle bosses |
| 4 | Mounting plate | Delamination at insert | Full assembly detachment | 5 | 1 | 5 | 5-wall base; CF-PETG only; 4× M5 |
| 5 | Push-fit fitting | Pull-out from manifold | Fluid leak, wet robot | 4 | 2 | 8 | 6 mm tube bead; 15 mm insert depth; PTFE seal |
| 6 | Nozzle tip | Clog | Uneven coverage | 2 | 3 | 6 | Standard TeeJet tips; strainer at inlet |
| 7 | Fluid hose | Kink at fold joint | Flow interruption | 3 | 3 | 9 | Hose routed inside hollow boom; 50 mm bend boss |
| 8 | Boom leg strike | Lateral impact | Boom fracture + robot stumble | 5 | 1 | 5 | 35 mm clearance margin to leg envelope |

---

## 5. COM Analysis

### Coordinate assumptions
- Robot COM: (0, 0) in top-rail plane
- Mast base offset from robot center: (+20 mm X, 0 mm Y) — slightly forward of center

### Component positions (approximate)
| Component | Mass (g) | X offset (mm) | Y offset (mm) |
|---|---|---|---|
| Mounting plate | 65 | +20 | 0 |
| Vertical mast | 45 | +20 | 0 |
| Manifold block | 35 | +20 | 0 |
| Pivot hub | 30 | +20 | 0 |
| Inner boom L+R | 80 | +20 | 0 (symmetric) |
| Hinge L+R | 40 | +20 | 0 (symmetric) |
| Outer boom L+R | 90 | +20 | 0 (symmetric) |
| Nozzle holders ×5 | 50 | +20 | 0 (symmetric) |
| Hardware (total) | 95 | +20 | 0 (approx symmetric) |
| Fluid (static fill) | 40 | +20 | 0 (approx) |
| **Total** | **570** | | |

### Result
System is left-right symmetric; Y COM shift = 0 mm (by design).
X COM shift ≈ +20 mm forward — acceptable, within 20 mm NR-02 limit.
Vertical COM raises robot COM by approximately (570 g × 85 mm lift) / 12,000 g ≈ 4 mm — negligible.
