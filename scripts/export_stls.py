"""
export_stls.py — Batch STL export helper for AgriBot Spray Arm (Fusion 360 API)

Usage:
    Run from within the Fusion 360 Script Editor (Scripts & Add-Ins → Scripts → Run).
    STLs are exported to <project_root>/cad/exports/stl/ with pre-set print orientations.

Requirements:
    - Fusion 360 with Python API
    - Assembly must be open as the active document
    - All components must be named exactly as in COMPONENT_MAP below
"""

import adsk.core
import adsk.fusion
import adsk.cam
import os
import traceback

# ── Configuration ──────────────────────────────────────────────────────────────

# Relative to this script's location (adjust if needed)
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "cad", "exports", "stl")

# Map: Fusion component name → export filename (without .stl)
# Orientation note: Fusion exports in component's local coordinate frame.
# Each component should already be modeled in its print-optimal orientation.
COMPONENT_MAP = {
    "AG-P01_MountingPlate":       "mounting_plate",
    "AG-P02_VerticalMast":        "vertical_mast",
    "AG-P03_PivotHub":            "pivot_hub",
    "AG-P04_InnerBoomArm":        "inner_boom_arm",        # print once, mirror for L/R
    "AG-P05_OuterBoomArm":        "outer_boom_arm",        # print once, mirror for L/R
    "AG-P06_HingeKnuckle":        "hinge_knuckle",         # integrated into outer boom
    "AG-P07_ManifoldBlock":       "manifold_block",
    "AG-P08_NozzleHolder":        "nozzle_holder",
    "AG-P08b_NozzleHolder_CL":    "nozzle_holder_center",  # strainer seat variant
    "AG-P09_HoseGuideClip":       "hose_guide_clip",
    "AG-P10_BoomTipCap":          "boom_tip_cap",
}

# STL export settings
REFINEMENT = adsk.fusion.MeshRefinementSettings
MESH_REFINEMENT = adsk.fusion.MeshRefinementMedium   # Medium quality for FDM use


# ── Main ───────────────────────────────────────────────────────────────────────

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)

        if not design:
            ui.messageBox("No active Fusion 360 design found.")
            return

        os.makedirs(OUTPUT_DIR, exist_ok=True)

        root = design.rootComponent
        exported = []
        skipped = []

        for occurrence in root.allOccurrences:
            comp = occurrence.component
            if comp.name in COMPONENT_MAP:
                filename = COMPONENT_MAP[comp.name] + ".stl"
                filepath = os.path.join(OUTPUT_DIR, filename)

                export_mgr = design.exportManager
                stl_opts = export_mgr.createSTLExportOptions(comp, filepath)
                stl_opts.meshRefinement = adsk.fusion.MeshRefinementMedium
                stl_opts.isBinaryFormat = True

                export_mgr.execute(stl_opts)
                exported.append(filename)

        # Report
        found_keys = [o.component.name for o in root.allOccurrences
                      if o.component.name in COMPONENT_MAP]
        skipped = [k for k in COMPONENT_MAP if k not in found_keys]

        msg = f"Exported {len(exported)} STL(s) to:\n{OUTPUT_DIR}\n\n"
        if exported:
            msg += "Exported:\n" + "\n".join(f"  ✓ {f}" for f in exported)
        if skipped:
            msg += "\n\nNot found (check component names):\n"
            msg += "\n".join(f"  ✗ {k}" for k in skipped)

        ui.messageBox(msg, "STL Export Complete")

    except Exception:
        if ui:
            ui.messageBox("Export failed:\n" + traceback.format_exc())
