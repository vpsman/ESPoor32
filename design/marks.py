from math import cos, radians, sin

import cadquery as cq

RISE = 0.24
Z_CENTRE = 3.88


def badge(code, x=10.98, out=12.38):
    # Draw face-on from the RESET side. Rotate the opposite side into place.
    def plane():
        return cq.Workplane("XZ", origin=(x, -out + 0.08, Z_CENTRE))

    if code == "upload":
        a = (
            plane()
            .polyline(
                [
                    (-1.50, 0.42),
                    (0, 1.92),
                    (1.50, 0.42),
                    (1.03, -0.05),
                    (0.33, 0.65),
                    (0.33, -0.60),
                    (-0.33, -0.60),
                    (-0.33, 0.65),
                    (-1.03, -0.05),
                ]
            )
            .close()
            .moveTo(0, -1.43)
            .slot2D(3.12, 0.62)
        )
    elif code == "reset":

        def polar(r, t):
            return (r * cos(radians(t)), r * sin(radians(t)) - 0.12)

        a = (
            plane()
            .moveTo(*polar(1.70, 196))
            .threePointArc(polar(1.70, 341), polar(1.70, 90))
            .lineTo(0, 2.01)
            .lineTo(-1.23, 1.25)
            .lineTo(0, 0.49)
            .lineTo(0, 0.92)
            .threePointArc(polar(1.04, -19), polar(1.04, 196))
            .close()
        )
    p = a.extrude(RISE + 0.08)
    p = p.faces("<Y").edges().chamfer(0.18)
    if code in ("upload",):
        p = p.rotate((x, 0, 0), (x, 0, 1), 180)
    return p
