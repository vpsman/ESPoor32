"""Common primitives in assembled coordinates, in millimetres."""

import cadquery as cq


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def pair(obj):
    return obj.union(obj.mirror("XZ"))


def rib(a, b, pts):
    return cq.Workplane("YZ", origin=(a, 0, 0)).polyline(pts).close().extrude(b - a)


def along_x(y0, y1, pts):
    return cq.Workplane("XZ", origin=(0, y1, 0)).polyline(pts).close().extrude(y1 - y0)
