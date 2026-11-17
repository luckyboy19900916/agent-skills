#!/usr/bin/env python3
"""Two-view dimensioned drawing of a STEP part: front (looking along +Y) and top, visible and hidden lines.

Usage: python3 step_drawing.py PART.step OUT_PREFIX
Writes OUT_PREFIX.svg and OUT_PREFIX.dxf with overall width and height dimensions; check them against the
parametric source before anyone uses the drawing. Requires build123d (tested with 0.13).
"""
import sys

from build123d import (Compound, Draft, ExportDXF, ExportSVG, ExtensionLine, LineType, Location, Unit,
                       Vector, import_step)

step, out = sys.argv[1], sys.argv[2]
part = import_step(step)
box = part.bounding_box()
draft = Draft(font_size=2.5, decimal_precision=2, display_units=False, arrow_length=2.5, line_width=0.18)
svg = ExportSVG(unit=Unit.MM, line_weight=0.18)
svg.add_layer("visible", line_weight=0.25)
svg.add_layer("hidden", line_weight=0.13, line_type=LineType.ISO_DASH)
svg.add_layer("dims", line_weight=0.13)
dxf = ExportDXF(unit=Unit.MM)
for layer in ("visible", "hidden", "dims"):
    dxf.add_layer(layer, line_type=LineType.ISO_DASH if layer == "hidden" else LineType.CONTINUOUS)
placed = {}
gap = box.size.Z + box.size.Y / 2 + 20
for name, origin, up, shift in (
    ("front", (0, -10 * max(box.size), box.center().Z), (0, 0, 1), Vector(0, 0)),
    ("top", (0, 0, 10 * max(box.size)), (0, 1, 0), Vector(0, -gap)),
):
    visible, hidden = part.project_to_viewport(origin, viewport_up=up, look_at=box.center())
    visible = Compound(visible).moved(Location(shift))
    hidden = Compound(hidden).moved(Location(shift))
    placed[name] = visible
    for exporter in (svg, dxf):
        exporter.add_shape(visible, layer="visible")
        exporter.add_shape(hidden, layer="hidden")
front, top = placed["front"].bounding_box(), placed["top"].bounding_box()
for dim in (
    ExtensionLine(border=[(front.min.X, front.min.Y), (front.max.X, front.min.Y)], offset=-8, draft=draft),
    ExtensionLine(border=[(front.max.X, front.min.Y), (front.max.X, front.max.Y)], offset=-8, draft=draft),
    ExtensionLine(border=[(top.min.X, top.max.Y), (top.max.X, top.max.Y)], offset=6, draft=draft),
):
    for exporter in (svg, dxf):
        exporter.add_shape(dim, layer="dims")
svg.write(out + ".svg")
dxf.write(out + ".dxf")
print("DRAWN", out, "size_mm", round(box.size.X, 2), round(box.size.Y, 2), round(box.size.Z, 2))
