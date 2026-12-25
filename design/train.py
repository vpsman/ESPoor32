"""VIRM double-deck saloon, end vestibules, cab and running gear."""

import cadquery as cq
from emblem import SIDE_WIDTH, SIDE_X, SIDE_Z, rings
from shapes import along_x, box, pair, rib

WINDOWS = (21.94, 28.33, 34.72, 41.11)
DOORS = (9.90, 53.15)


def side(x0, x1, z0, z1, r):
    return box(x0, x1, 10.65, 13, z0, z1).edges("|Y").fillet(r)


def slots():
    cuts = []
    for x in WINDOWS:
        cuts.append(side(x - 2.46, x + 2.46, 17.42, 21.74, 0.81).val())
        cuts.append(side(x - 2.46, x + 2.46, 7.40, 10.22, 0.63).val())
    for ctr in DOORS:
        for x in (ctr - 2.13, ctr + 2.13):
            cuts.append(side(x - 1.26, x + 1.26, 13.14, 16.76, 0.70).val())
    # High driver side light under the curve of the roof.
    cab = along_x(10.65, 13, [(59.52, 18.85), (66.60, 18.85), (63.73, 22.30), (59.52, 22.30)])
    cuts.append(cab.edges("|Y").fillet(0.51).val())
    return cq.Compound.makeCompound(cuts)


def train(c):
    vents = slots()
    c = c.cut(vents).cut(vents.mirror("XZ"))
    # Continuous glazing, slightly wider at the top. Horizontal bridge at
    # the bottom spans the width with the roof against the print plate.
    window = rib(64, 78, [(-7.20, 15.92), (7.20, 15.92), (8.05, 21.36), (-8.05, 21.36)])
    c = c.cut(window.edges("|X").fillet(0.62))
    # Two pairs of running lights flanking the centre lamp.
    bezel = box(75.075, 76, 1.52, 7.99, 8.89, 11.83).edges("|X").fillet(1.30)
    c = c.cut(pair(bezel))
    for y in (3.20, 6.31):
        lamp = cq.Workplane("YZ", origin=(69, y, 10.36)).circle(1.05).extrude(9)
        c = c.cut(pair(lamp))
    # Sliding door pairs, shallow rims held above the side switch centres.
    for x in DOORS:
        for d in (-2.13, 2.13):
            px = x + d
            rim = box(px - 2.38, px + 2.38, 12.27, 12.56, 8.35, 19.22).edges("|Y").fillet(0.84)
            inner = box(px - 1.83, px + 1.83, 12.08, 13, 8.94, 18.63).edges("|Y").fillet(0.42)
            c = c.union(pair(rim.cut(inner)))
    # Narrow crew door below the cab quarter light.
    frame = box(59.04, 63.74, 12.25, 12.56, 7.12, 17.92).edges("|Y").fillet(0.90)
    recess = box(59.62, 63.16, 12.11, 13, 7.70, 17.34).edges("|Y").fillet(0.38)
    c = c.union(pair(frame.cut(recess))).cut(pair(side(60.40, 62.38, 12.60, 16.58, 0.85)))
    ns = cq.Workplane("XZ", origin=(SIDE_X, -12.30, SIDE_Z))
    for loop in rings(SIDE_WIDTH):
        ns = ns.polyline(loop.tolist()).close()
    ns = ns.extrude(0.30)
    c = c.union(ns).union(ns.rotate((SIDE_X, 0, 0), (SIDE_X, 0, 1), 180))
    for x in (22.9, 56.35):
        body = (
            along_x(
                12.28,
                12.56,
                [(x - 5.50, 3.54), (x + 5.50, 3.54), (x + 6.42, 5.74), (x - 6.42, 5.74)],
            )
            .edges("|Y")
            .fillet(0.44)
        )
        for d in (-3.82, 3.82):
            wheel = cq.Workplane("XZ", origin=(x + d, 12.56, 3.75)).circle(2.27).extrude(0.34)
            body = body.union(wheel)
            body = body.cut(
                cq.Workplane("XZ", origin=(x + d, 12.72, 3.75)).circle(1.15).extrude(0.55)
            )
        c = c.union(pair(body))
    return c
