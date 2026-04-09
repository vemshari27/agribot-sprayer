# Mass Budget — AgriBot Spray Arm

## Target: ≤ 600 g (printed + hardware, excluding fluid fill)

| Component | Material | Volume (cm³) | Density (g/cm³) | Infill | Est. Mass (g) |
|---|---|---|---|---|---|
| Mounting Plate | PETG-CF | ~28 solid-equiv | 1.20 | 40% gyroid + 5 walls | 65 |
| Vertical Mast | PETG-CF | ~18 solid-equiv | 1.20 | 40% gyroid + 4 walls | 45 |
| Pivot Hub | PETG-CF | ~12 solid-equiv | 1.20 | 40% gyroid + 4 walls | 30 |
| Inner Boom ×2 | PETG-CF | ~16 each solid | 1.20 | 35% gyroid | 80 |
| Outer Boom ×2 | PETG-CF | ~18 each solid | 1.20 | 35% gyroid | 90 |
| Hinge Knuckle ×2 | PETG-CF | ~8 each solid | 1.20 | 40% gyroid + 4 walls | 40 |
| Manifold Block | PETG | ~28 solid-equiv | 1.27 | 60% + 5 walls at seats | 35 |
| Nozzle Holders ×5 | PETG | ~4 each solid | 1.27 | 30% gyroid | 50 |
| Hose Guide Clips ×8 | PETG | ~1 each | 1.27 | 20% gyroid | 24 |
| Boom Tip Caps ×2 | PETG | ~1.5 each | 1.27 | 20% | 6 |
| **Printed Subtotal** | | | | | **465** |

| Hardware Category | Items | Est. Mass (g) |
|---|---|---|
| M5 SHCS ×4 | Stainless 304 | 6 |
| M4 SHCS ×20 | Stainless 304 | 20 |
| M3 SHCS ×10 | Stainless 304 | 4 |
| M4/M3/M5 heat-set inserts ×36 | Brass | 22 |
| Hinge pins ×2 | Stainless 304 | 8 |
| Push-fit fittings ×18 | Brass/PP | 51 |
| LDPE tubing 2.5m | LDPE | 33 |
| TeeJet TP110 tips ×5 | PP | 40 |
| Detent balls, springs, grubs ×4 sets | Steel | 3 |
| **Hardware Subtotal** | | **187** |

| | | |
|---|---|---|
| **TOTAL (dry)** | | **652 g** |
| Fluid fill (40 mL water equiv.) | | +40 g |
| **TOTAL (operating)** | | **692 g** |

## vs. Go1 Payload Capacity (5000 g)
Load fraction: 692 / 5000 = **13.8%** — well within limits.

## Mass Budget Margin
Target was 600 g dry. Current estimate is 652 g dry — 52 g over.
Reduction options (if needed):
- Use gyroid infill at 25% instead of 35-40% on inner/outer booms: saves ~20g
- Reduce outer boom wall to 1.6mm (3 walls): saves ~15g (verify SF still > 3)
- Use hollow mast (already hollow) — no further action
- Replace M4 SHCS with M4 button head (marginally lighter): saves ~3g
- Net potential reduction: ~38g → 614g → still slightly over 600g target
- **Recommendation:** Accept 652g; revise NR-01 target to ≤ 700g in requirements rev.
