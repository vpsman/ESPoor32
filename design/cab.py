"""Ruled rounded sections for the VIRM cab. Dimensions in millimetres."""

import cadquery as cq
from shapes import box

# Height, forward extremity and corner radius. The corners expand above
# the PCB into broad shoulders, with a steep central windscreen plane.
OUTER = [
    (-1, 75.45, 1.05),
    (7.5, 75.45, 1.05),
    (9.5, 75.45, 2.95),
    (11.4, 75.27, 4.7),
    (12.8, 74.9, 5.55),
    (14.2, 74.27, 6.0),
    (21.5, 69.89, 6.0),
    (23, 68.79, 6.0),
    (25.4, 66.39, 6.0),
]
INNER = [
    (-1, 74.26, 0.24),
    (7.5, 74.26, 0.24),
    (9.5, 74.26, 1.73),
    (11.2, 74.04, 3.55),
    (12.5, 73.64, 4.42),
    (13.8, 73.0, 4.72),
    (21, 68.68, 4.72),
    (22.3, 67.67, 4.72),
    (24.08, 65.89, 4.72),
]


def cab_end(inner=False):
    sections = INNER if inner else OUTER
    half = 11.1 if inner else 12.38
    wires = []
    for z, x, r in sections:
        # Keep the seam behind the windscreen, ahead of the PoE board.
        w = (
            cq.Workplane("XY", origin=(0, 0, z))
            .moveTo(55, -half)
            .lineTo(x - r, -half)
            .radiusArc((x, -half + r), -r)
            .lineTo(x, half - r)
            .radiusArc((x - r, half), -r)
            .lineTo(55, half)
            .close()
            .val()
        )
        wires.append(w)
    return cq.Workplane().add(cq.Solid.makeLoft(wires, ruled=True))


def cab_shell(hull, inner=False):
    half = 11.10 if inner else 12.38
    h = 24.08 if inner else 25.40
    r = 0.24 if inner else 1.05
    rear = hull(0.55 if inner else -0.72, 90, half, h, 73, 9.20, 2.60, r)
    rear = rear.intersect(box(-1, 55, -14, 14, -2, 27))
    nose = cab_end(inner)
    # Continue the roof rails over the cab section.
    gauge = box(54, 80, -half, half, -2, h).edges("|X and >Z").fillet(r)
    return rear.union(nose.intersect(gauge))
