"""Window vents, doors, side emblems and bogies."""

import cadquery as cq
from emblem import SIDE_WIDTH, SIDE_X, SIDE_Z, rings
from shapes import along_x, box, pair


def slots():
    cuts = []

    def side(x0, x1, z0, z1, r):
        return box(x0, x1, 10.8, 13, z0, z1).edges("|Y").fillet(r)

    for x in (5.45, 11.75, 22.0, 28.30, 34.60, 40.90, 47.20):
        cuts.append(side(x - 2.06, x + 2.06, 17.50, 21.60, 0.91).val())
    cab = along_x(10.75, 13, [(52.4, 17.50), (60.02, 17.50), (54.29, 21.60), (52.4, 21.60)])
    cuts.append(cab.edges("|Y").fillet(0.67).val())
    # Air can cross below the main PCB between the board seats.
    cuts.append(side(33.25, 41.30, 2.52, 4.16, 0.80).val())
    # Lower deck. Full-width mullions between rounded window throats.
    for x in (24, 31, 38, 50.5, 57.5, 64.5):
        cuts.append(side(x - 2.27, x + 2.27, 7.44, 9.78, 0.66).val())
    return cq.Compound.makeCompound(cuts)


def train(c):
    vents = slots()
    c = c.cut(vents).cut(vents.mirror("XZ"))
    pane = box(53.6, 65, 0.93, 9.52, 18.50, 22.38).edges("|X").fillet(0.62)
    c = c.cut(pair(pane))
    # Paired narrow headlamps above the card opening.
    lamps = box(64, 74.9, 5.25, 9.30, 12.25, 13.98).edges("|X").fillet(0.78)
    c = c.cut(pair(lamps))

    def panel(x0, x1, z0, z1, r):
        return box(x0, x1, 12.28, 12.56, z0, z1).edges("|Y").fillet(r)

    door = panel(14.86, 19.42, 8.35, 22.28, 1.10).cut(
        box(15.46, 18.82, 12.17, 13, 8.95, 21.68).edges("|Y").fillet(0.5)
    )
    glass = panel(15.96, 18.32, 17.50, 21.14, 0.55)
    handle = panel(17.54, 18.23, 13.18, 15.15, 0.29)
    c = c.union(pair(door)).union(pair(glass)).union(pair(handle))
    # The two side emblems share the same blue layers.
    ns = cq.Workplane("XZ", origin=(SIDE_X, -12.30, SIDE_Z))
    for loop in rings(SIDE_WIDTH):
        ns = ns.polyline(loop.tolist()).close()
    ns = ns.extrude(0.30)
    c = c.union(ns).union(ns.rotate((SIDE_X, 0, 0), (SIDE_X, 0, 1), 180))
    for x in (25.1, 56.35):
        body = (
            along_x(
                12.28, 12.56, [(x - 5.50, 3.54), (x + 5.50, 3.54), (x + 6.42, 5.9), (x - 6.42, 5.9)]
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
