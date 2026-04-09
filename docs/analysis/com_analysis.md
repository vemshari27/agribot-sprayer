# Center of Mass Analysis — AgriBot Spray Arm

## Coordinate System
Origin: Go1 geometric center at top-rail surface level.
- X+: robot forward
- Y+: robot left
- Z+: upward

## Go1 Reference COM (unloaded)
Per Unitree documentation and community measurements:
- Estimated at approximately (0, 0, -150mm) from top rail origin
  (150mm below top rail = roughly mid-body height)
- Mass: 12,000 g

## Spray Arm Component COMs

Each deployed component's centroid estimated relative to origin:

| Component | Mass (g) | X_cm (mm) | Y_cm (mm) | Z_cm (mm) |
|---|---|---|---|---|
| Mounting Plate | 65 | +20 | 0 | +4 |
| Vertical Mast | 45 | +20 | 0 | +42 |
| Pivot Hub | 30 | +20 | 0 | +85 |
| Manifold Block | 35 | +20 | +20 | +85 |
| Inner Boom L | 40 | +20 | +125 | +85 |
| Inner Boom R | 40 | +20 | -125 | +85 |
| Hinge L | 20 | +20 | +250 | +85 |
| Hinge R | 20 | +20 | -250 | +85 |
| Outer Boom L | 45 | +20 | +350 | +85 |
| Outer Boom R | 45 | +20 | -350 | +85 |
| Nozzle Holder CL | 10 | +20 | 0 | +75 |
| Nozzle Holder L1 | 10 | +20 | +200 | +75 |
| Nozzle Holder L2 | 10 | +20 | +400 | +75 |
| Nozzle Holder R1 | 10 | +20 | -200 | +75 |
| Nozzle Holder R2 | 10 | +20 | -400 | +75 |
| Hardware (distributed) | 187 | +20 | 0 | +60 |

## Spray Arm COM Calculation

Σm = 622 g (using hardware at distributed estimate)

X_arm = Σ(m_i × x_i) / Σm_i
All x_i = +20mm → X_arm = +20 mm

Y_arm = Σ(m_i × y_i) / Σm_i
Left-right symmetric → Y_arm = 0 mm ✓

Z_arm = Σ(m_i × z_i) / Σm_i
= (65×4 + 45×42 + 30×85 + 35×85 + 80×85 + 40×85 + 90×85 + 50×75 + 187×60) / 622
= (260 + 1890 + 2550 + 2975 + 6800 + 3400 + 7650 + 3750 + 11220) / 622
= 40495 / 622
≈ +65 mm above top rail

## Combined System COM Shift

Go1 mass: 12,000 g at (0, 0, -150)
Arm mass:    622 g at (+20, 0, +65)

X_combined = (12000×0 + 622×20) / (12000+622) = 12440 / 12622 = **+0.99 mm ≈ +1 mm**
Y_combined = 0 mm (symmetric)
Z_combined = (12000×(-150) + 622×65) / 12622 = (-1800000 + 40430) / 12622 = -1759570 / 12622 ≈ **-139.4 mm**

## Summary

| Shift | Value | Requirement | Status |
|---|---|---|---|
| Longitudinal (X) | +1 mm | ≤ 20 mm | ✓ PASS |
| Lateral (Y) | 0 mm | ≤ 20 mm | ✓ PASS |
| Vertical COM raise | +10.6 mm | No limit (monitor) | ✓ Negligible |

**Conclusion:** COM shift is negligible. Gait stability is not affected.
The +20mm X offset of the mast (slightly forward) was intentional to place the arm's
mass near the front of the Go1's usable payload zone, keeping it close to the robot's
natural COM rather than behind it where a rearward overhang would create a pitching moment.
