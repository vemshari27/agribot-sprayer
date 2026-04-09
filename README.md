# AgriBot Spray Arm — Quadruped-Mounted Agricultural Spray Subsystem

A lightweight, modular, 3D-printable spray arm designed for Go1-scale quadruped robots.
Focused on low mass, structural stiffness, field serviceability, and recruiter-facing
mechanical design presentation.

---

## Project Summary

This project delivers a complete mechanical design for a dorsal-mounted folding boom spray arm
targeting the Unitree Go1 (and equivalent 12 kg class quadrupeds). The subsystem attaches to
the robot's top mounting rail, extends a folding lateral boom to 900 mm working span, and
positions five flat-fan nozzles for precision canopy-level spray coverage.

No electronics, sensors, or pump internals are in scope. This is a pure mechanical design
exercise: geometry, tolerancing, material selection, assembly logic, and DFM for FDM/SLA
3D printing.

---

## Key Specifications

| Parameter | Value |
|---|---|
| Total boom span (deployed) | 900 mm |
| Folded width | ≤ 320 mm (within Go1 body footprint) |
| Mast height above body | 85 mm |
| Nozzle count | 5 (flat-fan, 110° TeeJet-style) |
| Nozzle spacing | 200 mm (center-to-center) |
| Spray height above ground | ~535 mm at standing posture |
| Estimated system mass | 480 g (printed) + 95 g (hardware) = 575 g total |
| COM shift from robot centerline | < 8 mm lateral, < 15 mm longitudinal |
| Primary print material | PETG-CF (structural), PETG (brackets/clips) |
| Fastener standard | M3 / M4 stainless steel |
| Fluid connection standard | 6 mm OD push-fit pneumatic fittings |
| Mounting interface | 4× M5 into Go1 top-rail threaded inserts |

---

## Subsystem Architecture

```
[Mounting Plate]
      |
  [Vertical Mast]
      |
  [Manifold Block] ── fluid inlet (1/4" barb)
      |
  [Boom Pivot Hub]
     / \
[Left Boom]   [Right Boom]
    |               |
[Hinge Joint] [Hinge Joint]
    |               |
[Outer Boom]  [Outer Boom]
    |               |
[Nozzle×2]   [Nozzle×2]
             +
         [Center Nozzle] (on manifold block)
```

---

## Repository Layout

```
agribot-sprayer/
├── README.md
├── cad/
│   ├── assembly/
│   │   ├── spray_arm_assembly.f3d          # Master Fusion 360 assembly
│   │   └── spray_arm_assembly.step         # Neutral exchange format
│   ├── parts/
│   │   ├── mounting_plate/
│   │   │   ├── mounting_plate.f3d
│   │   │   └── mounting_plate.step
│   │   ├── vertical_mast/
│   │   │   ├── vertical_mast.f3d
│   │   │   └── vertical_mast.step
│   │   ├── boom_arm/
│   │   │   ├── boom_arm_inner.f3d
│   │   │   ├── boom_arm_outer.f3d
│   │   │   └── *.step
│   │   ├── boom_hinge/
│   │   │   ├── hinge_knuckle.f3d
│   │   │   ├── hinge_pin_retainer.f3d
│   │   │   └── *.step
│   │   ├── nozzle_holder/
│   │   │   ├── nozzle_body.f3d
│   │   │   └── *.step
│   │   ├── fluid_manifold/
│   │   │   ├── manifold_block.f3d
│   │   │   └── *.step
│   │   ├── hose_guide/
│   │   │   └── hose_clip.f3d
│   │   └── tip_cap/
│   │       └── boom_tip_cap.f3d
│   ├── drawings/
│   │   ├── mounting_plate_drawing.pdf
│   │   ├── manifold_block_drawing.pdf
│   │   └── assembly_drawing.pdf
│   ├── renders/
│   │   ├── hero_render_deployed.png
│   │   ├── hero_render_folded.png
│   │   ├── exploded_view.png
│   │   ├── section_view_manifold.png
│   │   └── on_robot_context.png
│   └── exports/
│       ├── step/                           # Full STEP exports for each part
│       ├── stl/                            # Print-ready STLs (pre-oriented)
│       └── dxf/                            # 2D outlines for laser-cut jigs
├── docs/
│   ├── design_notes/
│   │   ├── 00_requirements.md
│   │   ├── 01_concept_selection.md
│   │   ├── 02_structural_analysis.md
│   │   └── 03_dfm_notes.md
│   ├── bom/
│   │   └── BOM.csv
│   └── analysis/
│       ├── mass_budget.md
│       └── com_analysis.md
├── media/
│   ├── portfolio/                          # High-res exports for portfolio site
│   └── thumbnails/                         # Social/GitHub preview crops
└── scripts/
    └── export_stls.py                      # Batch STL export helper (Fusion API)
```

---

## Design Decisions Log

See `docs/design_notes/` for full rationale. Key decisions:

- **Folding boom over rigid boom** — reduces folded width from 900 mm to 290 mm, fitting
  within the Go1 body envelope for transport and narrow-row navigation.
- **PETG-CF over PLA** — 40% higher stiffness-to-weight, better creep resistance under
  sustained fluid line tension, UV stable for outdoor use.
- **Push-fit fittings over barbed hose** — tool-free field disconnect, leak-resistant to
  6 bar, compatible with standard 6 mm agricultural tubing.
- **5-nozzle layout at 200 mm spacing** — covers 900 mm swath matching recommended
  TeeJet 110° flat-fan overlap at 500 mm spray height.
- **M5 dorsal mount** — Go1's top rail has four M5×0.8 blind threaded inserts at
  ~170 mm × 100 mm bolt pattern; mounting plate uses all four for redundancy.

---

## Print Settings (Recommended)

| Parameter | Structural Parts | Bracket/Clip Parts |
|---|---|---|
| Material | PETG-CF | PETG |
| Layer height | 0.15 mm | 0.20 mm |
| Infill | 40% gyroid | 20% gyroid |
| Walls | 4 | 3 |
| Top/Bottom layers | 5 | 4 |
| Supports | Tree (touching buildplate only) | None |
| Bed temp | 80°C | 70°C |
| Nozzle temp | 245°C | 235°C |
| Hardened nozzle | Required (CF abrasive) | Optional |

---

## Bill of Materials Summary

See `docs/bom/BOM.csv` for full detail. Hardware-only excerpt:

| Item | Qty | Spec |
|---|---|---|
| M5×16 SHCS | 4 | Dorsal mount |
| M4×20 SHCS | 8 | Mast-to-plate, hub-to-mast |
| M4×12 SHCS | 12 | Boom clamp screws |
| M3×16 SHCS | 10 | Nozzle body, hose guides |
| M4 hex nut | 8 | Hinge pin retention |
| 6 mm push-fit elbow | 5 | Nozzle inlets |
| 6 mm push-fit tee | 4 | Manifold branch points |
| 6 mm LDPE tubing | ~2.5 m | Fluid distribution |
| TeeJet TP11004 flat-fan tip | 5 | Spray nozzles |
| M5 nylon insert nut | 8 | Heat-set, mounting plate |
| M3 nylon insert nut | 20 | Heat-set, all printed parts |
| Stainless hinge pin Ø4×60 | 2 | Boom fold joints |
| PTFE tape | 1 roll | Fitting sealing |

---

## Failure Modes and Mitigations

See `docs/design_notes/02_structural_analysis.md` for full FMEA table.

| Failure Mode | Severity | Mitigation |
|---|---|---|
| Boom fatigue crack at hinge root | High | 8 mm wall fillet; 4-wall PETG-CF print; hinge offloads bending to pin |
| Nozzle tip clog | Medium | Standard replaceable TeeJet tips; strainer at manifold inlet |
| Hose kink at fold joint | Medium | Hose routed through hollow boom interior; 50 mm min bend radius boss |
| Mounting plate delamination | High | Heat-set M5 inserts; 5-wall base layer; PETG-CF only |
| COM shift causing gait instability | Medium | Mass budget capped at 600 g; symmetric boom; mast kept short |
| Leg strike on deployed boom | High | Boom height clears leg swing by 35 mm at worst-case posture |
| UV embrittlement | Low | PETG-CF UV stable; field parts replaceable in <10 min |

---

## Resume Bullets

```
• Designed a 575 g folding boom spray arm for a 12 kg quadruped robot (Go1-scale), achieving
  a 900 mm deployed swath within a 290 mm folded envelope; constrained COM shift to < 15 mm.

• Produced a fully parametric Fusion 360 CAD assembly with 8 unique 3D-printable parts,
  2D manufacturing drawings, exploded views, and print-ready STLs oriented for FDM.

• Applied DFM principles for PETG-CF FDM: heat-set insert patterns, 4+ perimeter walls on
  load-bearing joints, gyroid infill at 40%, and tree supports only where unavoidable.

• Conducted manual structural sanity checks on boom bending and hinge pin shear; selected
  Ø4 stainless pin with 2× safety factor against field-representative tip loading.

• Authored a failure mode analysis (FMEA-style) covering 7 failure scenarios with severity
  ratings and design mitigations.
```

---

## Portfolio Framing

> "This project demonstrates my ability to take an open-ended mechanical challenge —
> mounting a functional agricultural tool on a dynamic legged platform — and decompose it
> into a structured, manufacturable design. Every decision (material, joint type, mounting
> geometry, nozzle layout) is backed by a documented rationale. The deliverable is not a
> concept sketch: it is a complete, print-ready assembly with a BOM, manufacturing notes,
> and failure analysis."

**Target roles:** Mechanical Design Engineer, Robotics Hardware Engineer, Agricultural
Robotics, Product Development (Robotics)
