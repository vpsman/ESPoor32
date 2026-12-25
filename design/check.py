"""Run after build.py to check nominal slicer layers and assembly motion."""

import manifold3d as md
import numpy as np
import trimesh as tm
from case import CATCHES, HOOK, TOP, A, H, L, W
from train import WINDOWS

from build import OUTPUT

M = md.Manifold


def load(name):
    mesh = tm.load_mesh(OUTPUT / (name + ".stl"))
    m = M(md.Mesh(mesh.vertices.astype("float32"), mesh.faces.astype("uint32")))
    assert m.status() == md.Error.NoError
    return m


# Slice all pieces perpendicular to their actual print direction.
for name in ["Tray", "Cover"]:
    m = load(name)
    # Match the project layer centres, including the thicker section
    # after the last tray layer and clear of the snap pockets.
    z = 0.0
    last = None
    layers = 0
    while True:
        thick = 8.24 <= z < 18.44
        height = 0.20 if not layers or thick else 0.12
        if z + height / 2 >= m.bounding_box()[5]:
            break
        sect = m.slice(z + height / 2)
        assert not sect.is_empty(), (z, name)
        if last is not None:
            for region in sect.decompose():
                assert (region ^ last).area() > 1e-6, (name, z, region.bounds())
        last = sect
        z = round(z + height, 2)
        layers += 1
    print(name, layers, "slices checked for disconnected islands", flush=True)


def move(m, x=0, y=0, z=0):
    return m.translate((x, y, z))


def crop(m, x, y, z, sx, sy, sz):
    return m ^ move(M.cube((sx, sy, sz)), x, y, z)


def installed(name):
    m = load(name)
    y = m.bounding_box()[4] / 2
    if name == "Tray":
        return move(m, A, -y, 0)
    return move(m.rotate((180, 0, 0)), A, y, H)


# Check local rigid translations of the bar at all four actual catches.
# This checks clearance along the ramp and does not model material deformation.
# Real interlayer adhesion, friction, wear and stress concentrations are unknown.
tray = installed("Tray")
lid = installed("Cover")
assert abs((tray ^ lid).volume()) < 1.0e-4

# As the lid descends, each board sweeps from below the rim to its seated
# height in lid coordinates. Bound the tilted HAT board with margin in XYZ.
# This envelope excludes fasteners and components outside the board outline.
assert crop(lid, 15.30, -10.65, -1, 36.35, 21.30, 24.20).volume() < 1e-5
assert crop(lid, 0, -W / 2, -1, L, W, TOP + 1).volume() < 1e-5
for side in (-1, 1):
    # A 0.12 mm upward motion must reach each stop over its tray support.
    stop = crop(lid, 52.4, side * (W / 2 - 0.5) - 0.5, TOP, 2.85, 1, 0.12)
    assert stop.volume() > 0.005
print("Full cover descent clears the HAT and PCB envelopes, both edge stops retain the PCB")
for x in CATCHES:
    for side in (-1, 1):
        t = tray if side == 1 else tray.mirror((0, 1, 0))
        c = lid if side == 1 else lid.mirror((0, 1, 0))
        lug = crop(t, x - 3, 10, 1, 6, 5, 5.5)
        tongue = crop(c, x - 5, 10, 0, 10, 5, 7)
        # A rigid pull must be blocked and a spread catch must clear.
        assert (lug ^ move(tongue, z=1.5)).volume() > 0.65
        for dx, dy in [(0, 0), (0.15, -0.13), (-0.15, 0.13)]:
            for h in np.arange(0, 6.11, 0.1):
                reach = min(HOOK + 0.10, (h + 0.02) * 1.25, (0.71 / 1.42) * (4.52 - h - 1) - 0.32)
                displacement = max(0, reach - dy)
                assert displacement <= 0.661
                collision = (lug ^ move(tongue, dx, dy + displacement, h)).volume()
                assert collision < 0.0001, (x, side, dx, dy, h, collision)
print("Cover snap sweep passed", flush=True)
# Remaining stationary walls and edge stops must clear the tray during closure.
# Remove just the bosses covered by the separate snap check.
core = tray
for x in CATCHES:
    for y in (10.681, -14):
        core = core - move(M.cube((5.2, 3.319, 4.7)), x - 2.6, y, 1.8)
for h in np.arange(0, 8.3, 0.2):
    assert (core ^ move(lid, z=h)).volume() < 0.0001, ("Cover", h)
print("Cover tray sweep passed", flush=True)
for dx in [-0.04, 0.04]:
    assert (tray ^ move(lid, x=dx)).volume() < 0.0001
    assert (tray ^ move(lid, x=dx * 1.7)).volume() > 0.001
for z in [1.73, 2, 2.35]:
    # microSD swept envelope extends to the outside, 11 mm wide plus tolerance
    card = move(M.cube((35, 11.4, 1.10)), 62.95, -5.7, z)
    for m in [tray, lid]:
        assert abs((m ^ card).volume()) < 0.0001
# Sweep cable projections, including a short plug on a centred board
# and a case with 0.12 mm of rearward board travel.
for exposed, shift in [(0.31, 0), (0.35, 0.12), (0.50, 0.12)]:
    plug = move(M.cube((15, 16, 7)), -15.5 - exposed + shift, -8, -0.5)
    for m in [tray, lid]:
        assert abs((m ^ plug).volume()) < 0.0001
assert (tray ^ move(M.cube((15, 16, 7)), -15.5, -8, -0.5)).volume() > 0.001
print("Longitudinal slide, card path and plug clearance checks passed")


# The old stepped seam ran across these two patches on each cab corner.
# They must be solid cover, with the tray entirely behind them.
for sign in (-1, 1):
    c = lid if sign == 1 else lid.mirror((0, 1, 0))
    t = tray if sign == 1 else tray.mirror((0, 1, 0))
    for patch in (
        move(M.cube((0.84, 4.30, 6.47)), 74.60, 7.01, 1.001),
        move(M.cube((3.29, 0.78, 6.47)), 71.10, 11.59, 1.001),
    ):
        assert (patch - c).volume() < 1e-5
        assert (patch ^ t).volume() < 1e-5
    # The card should pass from the cab into a slightly wider guide with
    # no inward-facing step, even with small lateral errors in assembly.
    mouth = crop(c, 74, 6, 1.5, 2, 6.8, 1.7)
    rail = crop(t, 74.055, 5, 1.5, 0.005, 2.54, 1.7)
    assert not mouth.is_empty() and not rail.is_empty()
    assert rail.bounding_box()[1] - mouth.bounding_box()[1] > 0.18
    key = crop(t, 72.8, 9.5, 1.0, 1.4, 2.1, 6.3)
    for h in (0, 2, 4):
        assert (key ^ move(c, x=0.35, z=h)).volume() > 0.20
print("Wraparound cab, guide transition and internal stops passed")

# Check the full wall between the bogies and the open windows above it.

for sign in (-1, 1):
    sill = move(M.cube((8.05, 1.26, 1.64)), 33.25, sign * 11.74 - 0.63, 2.52)
    assert (sill - lid).volume() < 1e-5
for x in WINDOWS:
    for z in (8.81, 19.58):
        assert crop(lid, x - 1.60, -13, z - 0.80, 3.20, 26, 1.60).volume() < 1e-5
print("Solid lower sides and open windows on both decks passed")
