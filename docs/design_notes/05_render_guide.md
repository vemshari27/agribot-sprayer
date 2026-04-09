# Render Guide — AgriBot Spray Arm

Portfolio-quality render specifications. All renders produced in Fusion 360 Render
workspace unless noted. Post-processing in Inkscape (free) or Affinity Designer.

---

## Render 1 — Hero: Deployed (PRIMARY PORTFOLIO IMAGE)

**File:** `media/portfolio/hero_render_deployed_4K.png`
**Thumbnail:** `media/thumbnails/hero_deployed_thumb.png` (1280×720)

### Setup
- Camera: Perspective, 50mm focal length equivalent
- Position: Front-left, 30° elevation, 45° azimuth from robot forward
- Target: Center of boom span at nozzle level
- Background: `Fusion Environment → Simple White` or `Overcast Day`
- Ground plane: Enabled, slight reflection 0.1

### Lighting
- Key: 3500K warm, top-right, 70% intensity
- Fill: 5000K cool, bottom-left, 30%
- Rim: 6500K, rear-right, 50%

### Appearances
| Surface | Appearance setting |
|---|---|
| PETG-CF parts | Plastic → Matte → RGB(35, 35, 38) dark charcoal |
| PETG parts (nozzles, manifold) | Plastic → Matte → RGB(220, 75, 25) signal orange |
| Stainless hardware | Metal → Brushed Stainless |
| Hinge pins | Metal → Polished Steel |
| Go1 reference body | Plastic → Semi-Gloss → RGB(200, 200, 200) ghost grey, 30% opacity |

### Post-processing
- Overlay dimension annotation lines (white, 1pt, with arrowheads):
  - `← 900 mm →` spanning full boom at nozzle level
  - `↕ 535 mm` from ground to nozzle
  - `↕ 85 mm` mast height
- Logo-free; only project name text in bottom-right corner (8pt sans-serif, 50% white)

---

## Render 2 — Hero: Folded

**File:** `media/portfolio/hero_render_folded_4K.png`

### Setup
- Same camera as Render 1
- Outer booms rotated to 165° fold angle
- Add envelope rectangle overlay (dashed white): 290mm × 530mm showing package width

### Notes
- This image communicates the storage/transit use case
- Include brief caption in post: "Folded: 290 mm (within robot body width)"

---

## Render 3 — Exploded View

**File:** `media/portfolio/exploded_view_4K.png`

### Setup
- Fusion 360 Animation workspace
- Explode each component along its primary assembly axis:
  - Mounting plate: -40mm Z
  - Mast: -30mm Z from plate
  - Hub: -25mm Z from mast
  - Manifold: -30mm X from hub
  - Inner booms: ±60mm Y from hub
  - Hinges: ±40mm Y from inner booms
  - Outer booms: ±60mm Y from hinges
  - Nozzles: -30mm Z from boom tips
  - Hose clips: scattered along boom length +10mm Z
- Camera: top-front isometric, 60° elevation

### Post-processing (Inkscape)
- Export Fusion frame as PNG at 4K, transparent background
- Add leader lines from each component to callout labels:
  ```
  1. Mounting Plate (PETG-CF)
  2. Vertical Mast (PETG-CF)
  3. Pivot Hub (PETG-CF)
  4. Manifold Block (PETG)
  5. Inner Boom Arm (PETG-CF) ×2
  6. Fold Hinge Knuckle (PETG-CF) ×2
  7. Outer Boom Arm (PETG-CF) ×2
  8. Nozzle Holder (PETG) ×5
  9. Hose Guide Clip (PETG) ×8
  10. TeeJet TP11004 Nozzle Tip ×5 [off-the-shelf]
  11. Ø4mm Stainless Hinge Pin ×2 [hardware]
  ```
- White background; charcoal leader lines 0.75pt; labels in 9pt Mono/Inter font

---

## Render 4 — Section View: Manifold Block

**File:** `media/portfolio/section_manifold_FHD.png`

### Setup
- Fusion 360 Design workspace → Inspect → Section Analysis
- Section plane: XZ, at Y=0 (mid-plane of manifold)
- Color-code fluid channels: cyan/teal fill on section face
- Camera: front orthographic view of manifold in section
- Resolution: 1920×1080

### Notes
- This image is the key DFM detail view
- Shows: inlet path → internal distribution channel → five outlet branches
- Add annotation: "Internal 6mm fluid channels; 100% solid infill at fitting seats"

---

## Render 5 — On-Robot Context

**File:** `media/portfolio/on_robot_context_4K.png`

### Setup
- Import simplified Go1 body mesh (available on GrabCAD or model from scratch as
  a 598×290×100mm rounded body + simplified leg silhouettes)
- Attach spray arm assembly at correct mounting location
- Pose legs in trot stance (approximately: front legs forward 150mm, rear legs back 150mm)
- Camera: rear-left 3/4 view, 20° elevation, showing full robot + deployed spray arm
- Environment: subtle outdoor lighting (Fusion: Overcast Outdoor environment)
- Ground plane: light concrete texture or simple grey

### Annotations (post)
- "12 kg quadruped platform (Go1-scale)"
- "900 mm spray swath"
- "535 mm above ground"
- Show leg envelope exclusion zone as a translucent red volume to the sides of the robot

---

## Render 6 — Detail: Fold Hinge

**File:** `media/portfolio/detail_hinge_FHD.png`

- Close-up on one hinge joint; outer boom at 45° fold angle (mid-fold)
- Shows: knuckle geometry, pin, hard-stop boss, detent ball pocket
- Add callout: "Stainless Ø4 pin", "Hard stop at 0° (deployed)", "Detent at 165° (folded)"
- Resolution: 1920×1080

---

## Portfolio Page Suggested Layout

```
┌─────────────────────────────────────────────────────┐
│  [Render 1 — Hero Deployed]          (large, 2/3 W) │
│                                                     │
├──────────────┬──────────────────────────────────────┤
│ [Render 3    │  [Render 5 — On-Robot]               │
│  Exploded]   │                                      │
├──────────────┴──────────────────────────────────────┤
│ [Render 4 — Section]  │ [Render 6 — Hinge Detail]   │
└──────────────────────────────────────────────────────┘
```

Body text (2–3 sentences max):
> A 575 g modular folding boom spray arm for 12 kg quadruped robots. Designed for field
> swappability: 5 standard TeeJet nozzle tips, push-fit fluid connections, and a tool-free
> fold mechanism that brings the 900 mm working width within the robot's own body footprint.
> All parts 3D-printable on a consumer FDM printer.
