# Concept Selection — AgriBot Spray Arm

## Concepts Evaluated

### Concept A — Rigid Fixed Boom
- Single-piece boom extending 900 mm laterally, no fold mechanism
- Pros: maximum stiffness, minimum parts, no alignment issues
- Cons: 900 mm width makes narrow-row navigation impossible; shipping impractical
- **Eliminated:** violates FR-04 (fold requirement)

### Concept B — Telescoping Boom
- Inner/outer tube sections that slide and lock with a thumb screw
- Pros: continuous length adjustment; smooth profile
- Cons: tube-in-tube requires tight tolerances (difficult FDM); sliding surfaces wear;
  locking under vibration unreliable without additional mechanism
- **Eliminated:** FDM tolerances and vibration lock risk

### Concept C — Two-Stage Folding Boom (Selected)
- Inner boom pinned to pivot hub; outer boom hinged to inner boom at midpoint
- Both sides fold upward/inward to rest within body width
- Pros: clean fold geometry; proven in agricultural equipment; hinge is a separate
  printable part with replaceable pin; stiffness in deployed position from boom wall thickness
- Cons: two hinge points per side (4 total) add assembly steps; hinge alignment is critical
- **Selected:** best balance of packaged size, stiffness, and printability

### Concept D — Horizontal Rear-Extending Arm
- Single boom extending rearward ~800 mm from robot tail, like a rear-mounted broadcast nozzle
- Pros: no leg interference at all; simple geometry
- Cons: nozzles only cover the robot's track, not a wide swath; severe longitudinal COM shift;
  boom would drag in tall crops; limited swath width
- **Eliminated:** insufficient swath width and COM problem

## Selected Concept Detail — Concept C

### Deployed State
```
                    ← 450 mm →   ← 450 mm →
 [tip]──[outer boom]──[hinge]──[inner boom]──[hub]──[inner boom]──[hinge]──[outer boom]──[tip]
   N4       ~200mm        N3      ~200mm      N5(c)    ~200mm        N2       ~200mm        N1
```
- Hub mounts atop vertical mast at centerline of robot body
- Inner booms extend 250 mm each side from hub
- Hinge at 250 mm; outer boom extends additional 200 mm
- Nozzles at: 400 mm each tip, 200 mm each inner, 0 mm center
  → spacings: 200 mm c-t-c → 5 nozzles × 200 mm = 800 mm active span, with 50 mm
  margin each end = 900 mm total boom length

### Folded State
```
        [outer boom folded up]
              |
[inner boom]──[hub]──[inner boom]
        |              |
 [outer boom folded up]
```
- Outer booms rotate 165° inward around fold hinge to stand nearly vertical
- Folded envelope: 290 mm wide × 85 mm tall × 530 mm long
- Fits within Go1 body silhouette from above

### Fold Hinge Mechanism
- Two-knuckle printed hinge; 4 mm stainless pin passes through all three knuckles
- Pin retained by M4 nylock nut on one end, snap-fit cap on other (replaceable)
- Detent at 0° (deployed) and 165° (folded): shallow ball-plunger dimple molded into
  outer boom wall engages a 3 mm steel ball in the inner boom hinge face
- Deployed position: boom wall contacts a hard stop boss on inner boom (positive stop,
  no reliance on friction)
