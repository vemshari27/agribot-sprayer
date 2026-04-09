# CAD Modeling Workflow — AgriBot Spray Arm

Software: Autodesk Fusion 360 (parametric, free for personal use)
Alternatively: FreeCAD 0.21+ with Part Design workbench

---

## Phase 0 — Project Setup

1. Create a new Fusion 360 project: `AgriBot_SprayArm_2023`
2. Enable "Design History" (timeline-based parametric modeling)
3. Set units: millimeters, 3 decimal places
4. Create a Named Component at top level for each major subassembly

---

## Phase 1 — Master Parameters (User Parameters Table)

Before modeling any geometry, define all driving parameters.
In Fusion 360: `Modify → Change Parameters → + (User Parameter)`

```
Parameter Name          Value       Description
─────────────────────────────────────────────────────────────────
boom_half_span          450 mm      Half of total deployed span
inner_boom_length       250 mm      From hub to fold hinge
outer_boom_length       200 mm      From hinge to tip
boom_width              22 mm       Outer boom cross-section width
boom_height             14 mm       Outer boom cross-section height
boom_wall               2 mm        Wall thickness of boom sections
nozzle_spacing          200 mm      Center-to-center nozzle distance
mast_height             85 mm       Mast height above mounting plate
mount_bcd_x             170 mm      M5 bolt circle diameter, X direction
mount_bcd_y             100 mm      M5 bolt circle diameter, Y direction
hinge_pin_dia           4 mm        Hinge pin outer diameter
hinge_bore_dia          4.2 mm      Hinge bore (slip fit)
m3_insert_dia           4.8 mm      M3 heat-set insert bore diameter
m4_insert_dia           5.9 mm      M4 heat-set insert bore diameter
m5_insert_dia           6.9 mm      M5 heat-set insert bore diameter
channel_dia             6 mm        Internal fluid channel diameter
fitting_od              9.5 mm      Push-fit fitting body OD (seat in manifold)
```

All geometry must reference these parameters — no hardcoded dimensions.

---

## Phase 2 — Reference Geometry

1. Create a new component: `[Reference] Go1_Body`
2. In a new sketch on the XY plane, draw a 598×290 mm rectangle (Go1 top footprint)
3. Mark the four M5 insert positions at ±85mm X, ±50mm Y from center
4. Mark the leg envelope exclusion zones: ±180mm Y from centerline, hatched
5. Lock this component — it is reference only, never modified
6. This sketch will be the anchoring plane for all subsequent components

---

## Phase 3 — Mounting Plate (AG-P01)

**Goal:** Flat plate that interfaces with Go1 M5 inserts; carries the mast.

Step 3.1 — Sketch on XY plane
- Draw 185×130 mm rectangle, centered at (0,0)
- Add 10mm corner radii (fillet sketch)
- Mark 4× M5 insert centers at ±85mm X, ±50mm Y
- Mark 4× M4 insert centers at ±40mm X, ±25mm Y (mast foot pattern)
- Mark cable pass-through slot: 30×10 mm at rear center

Step 3.2 — Extrude
- Base plate: extrude 8 mm upward

Step 3.3 — Lightening pockets
- On top face, sketch pocket grid: 4× rectangular pockets 50×40mm, 1.5mm walls
- Extrude-cut 5mm deep (leaving 3mm base)

Step 3.4 — M5 insert bores
- Sketch 4× circles Ø6.9mm at M5 positions
- Extrude-cut THROUGH (full 8mm depth)
- Add chamfer 0.5×45° at top entry for heat-set installation guide

Step 3.5 — M4 insert bores (mast foot)
- 4× Ø5.9mm bores, 7mm deep (blind)

Step 3.6 — Cable slot
- Extrude-cut 10×30mm slot at rear, full depth

Step 3.7 — Fillets
- 2mm fillet on all top edges
- 1mm fillet on lightening pocket walls

**Save as component, export STEP.**

---

## Phase 4 — Vertical Mast (AG-P02)

**Goal:** Hollow square tube rising 85mm from plate; carries hub at top.

Step 4.1 — Sketch on XY plane (mast foot face)
- Outer profile: 50×40mm rounded rectangle (r=5mm corners)
- Inner profile: 42×32mm (4mm wall) — shell for lightness

Step 4.2 — Extrude
- Extrude 85mm upward (Z direction)

Step 4.3 — Foot flange
- Add 5mm flange at base: extrude outer profile 3mm down, then add 4× M4 through-bores
  Ø4.4mm on a 40×25mm pattern (matches plate inserts)

Step 4.4 — Top face
- On top face, add 4× M4 insert bores (hub mounting) at 30×20mm pattern
- Add center Ø6mm bore for fluid line pass-through

Step 4.5 — Internal fluid channel
- Sketch Ø6mm circle at center of cross-section
- Extrude-cut full 85mm length (vertical channel)

**Save as component, export STEP.**

---

## Phase 5 — Manifold Block (AG-P07)

**Goal:** Central fluid distribution block; 1 inlet, 5 outlets; mounts to hub face.

Step 5.1 — Base body
- Sketch 90×60mm rectangle on YZ plane
- Extrude 40mm in X direction

Step 5.2 — Inlet channel
- On bottom face: sketch Ø6mm circle at center
- Extrude-cut 30mm up (inlet from below)
- Continue with Ø9.5mm bore × 15mm deep for fitting seat (counterbore)

Step 5.3 — Distribution channel (horizontal)
- Sketch Ø4mm channel along Y axis at Z=20mm (mid-height of block)
- Extrude-cut full 90mm width (side to side)
- Plug both ends with Ø4mm blind faces (leave 5mm solid)

Step 5.4 — Outlet bores (5×)
- Center outlet: on bottom face, Ø6mm bore connecting to Y-channel at center
- Left inner / right inner: on left and right side faces at Y=±30mm, Ø6mm bore to Y-channel
- Left tip / right tip: on left and right side faces at Y=±60mm, Ø6mm bore — extend internal
  channel to reach by adding Z-channel segments
- Each outlet: counterbore Ø9.5mm × 15mm deep for push-fit fitting seat

Step 5.5 — Hub mount face
- On back face: add 4× M4 through-bores on 30×20mm pattern (mates with hub)

Step 5.6 — Solid infill at fitting seats
- Modify → Physical Material → set manifold to PETG (not CF) for visual reference
- In slicer: print fitting seat regions at 100% infill using modifier mesh

**Save as component, export STEP.**

---

## Phase 6 — Pivot Hub (AG-P03)

**Goal:** Central node connecting mast top, manifold, and two inner booms.

Step 6.1 — Base block
- 70×60×50mm rectangular block
- Extrude from mast top face

Step 6.2 — Boom receiver slots (both sides)
- On ±Y faces: sketch 22×14mm rectangular slot (matches boom cross-section)
- Extrude-cut 30mm deep into hub body
- Add 4× M4 through-bores on side faces for boom clamp screws (2 per side)

Step 6.3 — Mast interface (bottom)
- Sketch 4× M4 through-bores matching mast top pattern
- Counterbore for screw head clearance

Step 6.4 — Manifold interface (front face)
- Add 4× M4 through-bores matching manifold back face pattern

Step 6.5 — Fluid pass-through
- Ø6mm bore from bottom (connects to mast internal channel) up through hub body
  to manifold face

**Save as component, export STEP.**

---

## Phase 7 — Inner Boom Arm (AG-P04)

Step 7.1 — Boom profile sketch
- On XZ plane: 22×14mm hollow rectangle, 2mm wall
- This is the cross-section; inner cavity is 18×10mm

Step 7.2 — Extrude
- Sweep/extrude 250mm in Y direction

Step 7.3 — Hub insertion end
- First 30mm: solid section (no inner cavity) for hub socket engagement
- Keep outer profile; fill inner with solid extrude

Step 7.4 — Hinge boss end
- Last 40mm: add hinge boss geometry
  - On top face at 225mm: add two knuckle lobes, each 20×14×12mm
  - Bore Ø4.2mm through both knuckles (hinge pin bore), perpendicular to boom length
  - Leave 12mm gap between knuckles for outer boom center knuckle

Step 7.5 — Internal hose channel
- Ø7mm bore running full length of inner cavity (hose routing)
- Exits at hub end through a flared Ø9mm entry boss (prevents hose kink)

Step 7.6 — Hard stop boss
- Add a 8×8×5mm boss on top face at 240mm, 1mm behind hinge — provides positive
  deployed stop when outer boom rotates to 0°

**Save, mirror for second instance (left/right are symmetric — use "Create Mirror" in assembly).**

---

## Phase 8 — Hinge Knuckle (AG-P06)

Step 8.1 — Center knuckle (on outer boom)
- 20×14×14mm rectangular block
- Ø4.2mm bore through height (matches boom Y-axis direction)
- Integrates flush with outer boom end face

Step 8.2 — Detent geometry
- Ø3mm blind bore at 165° position on knuckle OD (for folded detent)
- Ø3mm blind bore at 0° position (for deployed detent)
- Each bore 5mm deep; receives 3mm steel ball + spring + M3 grub screw from outside

Step 8.3 — Outer boom integration
- Model as part of outer boom (monolithic print)
- Verify 0.15mm clearance between inner and center knuckle faces

**Save as part of outer boom component.**

---

## Phase 9 — Outer Boom Arm (AG-P05)

Steps mirror Phase 7 but:
- Length: 200mm
- Hinge end is the center knuckle (Phase 8)
- Tip end: closed with 5mm solid end face; Ø9.5mm nozzle holder bore on bottom face
- Internal channel Ø7mm runs full length; exits at nozzle bore
- Add 10mm strain-relief boss at tip for hose clip

---

## Phase 10 — Nozzle Holder Body (AG-P08)

Step 10.1 — Body
- 55×30×25mm block
- Bottom face is the spray-face; top face mounts to boom tip

Step 10.2 — Fluid inlet
- On top face: Ø9.5mm bore × 15mm deep for push-fit fitting
- Ø6mm channel from inlet bore to nozzle tip seat

Step 10.3 — Nozzle tip seat
- TeeJet TP110 tip is 3/8-24 UNF thread
- Model: Ø11mm bore × 15mm deep with 3/8-24 UNF internal thread
  (in Fusion: use Thread feature with custom 3/8-24 UNF specification)
- 15° downward angle from horizontal for spray angle

Step 10.4 — Mounting flange
- 4mm flange on top face
- 2× M3 through-bores for attachment to boom tip face

Step 10.5 — Strainer seat (center nozzle only variant)
- Ø12mm × 8mm recess in inlet bore for 80-mesh inline strainer disc
- Retained by push-fit fitting shoulder

---

## Phase 11 — Assembly

Step 11.1 — Ground the reference Go1 body component
Step 11.2 — Insert Mounting Plate; ground at origin (plate sits on Go1 top face)
Step 11.3 — Insert Mast; Rigid joint to plate top face at mast foot pattern
Step 11.4 — Insert Pivot Hub; Rigid joint to mast top face
Step 11.5 — Insert Manifold Block; Rigid joint to hub front face
Step 11.6 — Insert Inner Booms (×2); Rigid joint to hub side boom receivers
Step 11.7 — Insert Hinge Knuckle + Outer Boom (×2); Revolute joint at hinge pin axis
  - Set limits: 0° (deployed) to 165° (folded)
  - Set rest angle: 0° (deployed)
Step 11.8 — Insert Nozzle Holders (×5); Rigid joint to boom tip faces and manifold outlets
Step 11.9 — Insert Hose Guide Clips (×8); Rigid joint to boom bodies
Step 11.10 — Apply appearances:
  - Printed PETG-CF parts: dark charcoal matte
  - Printed PETG parts: signal orange (visibility in field)
  - Stainless hardware: brushed metal
  - Nozzle tips: light grey

Step 11.11 — Animate fold sequence
  - Outer boom revolute joints: 0° → 165° (fold)
  - Capture keyframes for portfolio animation export

---

## Phase 12 — Drawings

For each of: mounting plate, manifold block, and assembly:

1. Insert → Drawing → From Design
2. Set sheet size: A3, title block with revision block
3. Add views: Front, Top, Right, Isometric
4. Add section view through manifold fluid channels
5. Annotate:
   - All critical dimensions (bore diameters, BCD patterns, overall envelope)
   - Tolerances: ±0.5mm general; Ø4.2 ±0.1mm (hinge bore); M5/M4/M3 thread callouts
   - Surface finish note: "FDM PETG-CF per DFM spec Doc 03"
   - Material block per part
6. Export as PDF to `cad/drawings/`

---

## Phase 13 — Render Setup (Fusion 360 Render Workspace)

### Render 1 — Hero Deployed (hero_render_deployed.png)
- Camera: 3/4 perspective, slightly above, front-left
- Background: ground plane with subtle grid, dark environment
- Resolution: 3840×2160 (4K)
- Lighting: soft studio 3-point
- Show: full assembly deployed, Go1 reference body visible in grey

### Render 2 — Hero Folded (hero_render_folded.png)
- Same camera but outer booms folded to 165°
- Highlight folded envelope overlay (add dimension annotation in post)

### Render 3 — Exploded View (exploded_view.png)
- Fusion 360: Animation workspace → Explode
- Pull components apart along their assembly axes
- Add leader callout labels in post (Inkscape or Illustrator)
- Export 4K transparent background, then composite onto white

### Render 4 — Section View Manifold (section_view_manifold.png)
- Design workspace → Section Analysis, cut through XZ plane at manifold center
- Shows internal fluid channels
- Render at 1920×1080

### Render 5 — On-Robot Context (on_robot_context.png)
- Import or model simplified Go1 body with leg silhouettes
- Show spray arm mounted, legs in trot pose
- Add dimension overlays: 900mm span, 535mm spray height, 85mm mast

---

## Phase 14 — Export for Portfolio

1. Export all STEP files to `cad/exports/step/`
2. Orient each part for printing; export STL to `cad/exports/stl/`
3. Export mounting plate DXF outline to `cad/exports/dxf/` (for laser-cut jig reference)
4. Export all renders to `media/portfolio/` at 4K
5. Create 1280×720 thumbnail crops for `media/thumbnails/`
6. Zip STL folder for GitHub release attachment
