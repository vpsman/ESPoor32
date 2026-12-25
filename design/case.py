"""ESPoor32, revision 25. All dimensions in mm.

X runs from the Ethernet end to the cab, Y across the board and Z upwards
from the outside of the tray. The board starts at X=0 and straddles Y=0.
"""

import cadquery as cq
from cab import cab_shell
from marks import badge
from shapes import along_x, box, pair, rib
from train import train

L, W = 72.8, 21.0
PCB = 1.6
PIN_X, PIN_Y = L - 1.58, 18.25 / 2
PIN_RX, PIN_RY = 0.54, 0.69
FLOOR = 1.0
SEAT = 4.68
TOP = SEAT + PCB
H = 25.40
ROOF = H - 1.32
SIDE = 11.10
WALL = 1.28
OUT = SIDE + WALL
TRACK = SIDE - 0.24
HOOK = 0.29
LIP = SIDE - 0.10
PAD = 10.68
A, B = -0.72, 75.45
BI = 74.26
CATCHES = (28, 56)
DEPTH = 0.42
JACK = 8.62
FACE = JACK - 0.13
# Registration is at the two front posts, independent of the jack.
POST_FRONT, POST_BACK = 0.28, 2.52
FIT = 0.045
POST_EDGE = 11.52 - FIT


# The two rear keys now lie inside the cab. The heel still registers the PCB.
HEEL_X = 72.855
HEEL_END = 74.06
HEEL_Y = 11.38
HEEL_TOP = 7.24
KEY_GAP = 0.18
KEY_FACE = HEEL_X - KEY_GAP
KEY_INNER = 10.74
POCKET_Y = HEEL_Y + 0.19


def tray():
    t = box(A, B, -OUT, OUT, 0, FLOOR).edges("|Z").fillet(1.05)
    # Label down. The steel socket occupies x57..63 and bottoms near 1.58.
    # Leave the original 1 mm floor under it. A relieved run-out beyond
    # the connector avoids a step against the card during extraction.
    # Lower the two side beds over the complete travel of the raised grip.
    deck = along_x(
        -7.75,
        7.75,
        [
            (63.90, 0.7),
            (B, 0.7),
            (B, 1.04),
            (74.45, 1.28),
            (69.5, 1.28),
            (68.5, 1.52),
            (64.32, 1.52),
            (63.90, 1.20),
        ],
    )
    # Stop the raised deck within the new mouth. The cover lands on the
    # flat blue floor along the whole of the visible cab end.
    deck = deck.cut(pair(box(HEEL_END, 76, 6.18, 8, 0.60, 2)))
    t = t.union(deck).faces("<Z").edges().chamfer(0.28)

    # Flare the underside of the grip opening at 45 degrees. Use matched
    # arcs to leave a strip beneath both edges even at the plate-facing bevel.
    def grip(z, d):
        p = box(68.40 - d, 79, -4.12 - d, 4.12 + d, z, z + 0.10)
        return p.edges("|Z and <X").fillet(1.38 + d).faces("<Z").wires().val()

    notch = cq.Solid.makeLoft([grip(-0.15, 1.35), grip(1.20, 0), grip(2.2, 0)], ruled=True)
    t = t.cut(notch)
    # Continuous rails run beside the entire socket, open up around the
    # metal body, and flare toward the rear. Leave its vertical path open.
    rail = (
        cq.Workplane("XY", origin=(0, 0, 0.7))
        .polyline(
            [
                (56.30, 7.16),
                (63.90, 7.16),
                (64.45, 5.98),
                (72.98, 5.98),
                (HEEL_END, 6.59),
                (HEEL_END, 7.95),
                (63.55, 7.95),
                (63.55, 8.74),
                (56.30, 8.74),
            ]
        )
        .close()
        .extrude(3.70)
    )
    # Socket entry chamfer while the hole pilots are still below the PCB.
    rail = rail.cut(rib(56.10, 63.90, [(6.85, 3.63), (7.72, 4.50), (6.85, 4.50)]))
    # Keep the ends below the entry roof. The rails start 0.19 mm wider
    # per side than the inner lip so the card cannot snag at the handoff.
    rail = rail.cut(box(72.97, 76, 5, 8, 3.32, 5)).cut(box(72.97, 76, 7.55, 9, 1, 6))
    t = t.union(pair(rail))
    # Six layers across the guides. Top is 0.28 mm below the PCB.
    # Both ends are open. First strands must bridge in Y between the rails.
    t = t.union(box(64.45, 72.97, -7.12, 7.12, 3.68, 4.40))
    # Flank stops limit inward travel beside each actuator. A third, firmer
    # abutment isolates the button zone from a grip around the case centre.
    for a, b, y, h in [
        (6.70, 8.04, 10.94, 2.88),
        (14.22, 15.04, 10.98, 2.88),
        (19.27, 20.13, 11.24, 4.0),
    ]:
        t = t.union(pair(box(a, b, 9.23, y, 0.69, h).edges("|Z").fillet(0.12)))
    # Thin closed pockets under screw ends. The nut stays above the floor.
    for y in (-PIN_Y, PIN_Y):
        t = t.cut(cq.Workplane("XY", origin=(17.07, y, 0.36)).circle(1.95).extrude(2))
    # Local standoffs instead of a second perimeter.
    for a, b, inside, edge in [
        (4.0, 6.40, 8.9, 10.94),
        (23.9, 32.1, 8.98, PAD),
        (42.4, 46.6, 8.98, TRACK),
        (51.85, 60.15, 8.45, PAD),
    ]:
        t = t.union(pair(box(a, b, inside, edge, FLOOR - 0.28, SEAT).edges("|Z").fillet(0.53)))
    # A single footprint and vertical walls for each rear support.
    pad = box(67.5, 72.88, 7.90, 10.94, 0.72, TOP + 0.04).edges("|Z").fillet(0.44)
    pad = pad.cut(box(67, 74, 7, 12, SEAT, 8))
    # Recess the thrust blocks behind the uninterrupted front wall. Their
    # outer ends engage the cover shoulders independently of the side catches.
    pad = pad.cut(box(68.86, 73, 10.52, 12, 0.60, 5))
    heel = box(HEEL_X, HEEL_END, 7.55, HEEL_Y, 0.64, HEEL_TOP)
    heel = heel.edges(">Z and |X and >Y").chamfer(0.14)
    # Carry the support into the heel below the PCB.
    t = t.union(pair(heel)).union(pair(box(72.0, 73.1, 7.55, 10.52, 0.64, SEAT)))
    t = t.union(pair(pad))
    # The only split on the face continues the two edges of the jack
    # straight down beside USB-C. The outer corners belong to the hood.
    face = box(A, -0.045, -FACE, FACE, 0.70, 6.56)
    face = face.union(pair(box(-0.4, 0.85, 4.0, FACE, 0.75, 3.35)))
    # Fit the lower radius to the shell. Straight bridge at the top
    # and printable corner chamfers keep first bridge strands anchored.
    slot = box(-3, 2, -5.01, 5.01, 1, 5.08).edges("|X and <Z").fillet(1.76)
    slot = slot.edges("|X and >Z").chamfer(1.04)
    for sign in (-1, 1):
        for y, z, r in [(5.01, 4.04, 1.52), (3.97, 5.08, 0.56)]:
            slot = slot.edges(cq.selectors.NearestToPointSelector((-0.5, y * sign, z))).fillet(r)
    face = face.cut(slot)
    t = t.union(face)
    # Captive posts behind the full-height bezel. Short, wider feet seat
    # last and take up play in both axes. The upper ends have running fit.
    # Stay within the sliding pocket. Keep the locating foot and the
    # entire board-facing plane, with a lead on the three free top edges.
    cap = 8.18
    post = box(0.33, 2.47, 10.56, 11.44, 0.68, cap)
    post = post.edges(">Z and |Y").chamfer(0.10)
    post = post.edges(">Z and >Y").chamfer(0.08)
    foot = box(POST_FRONT, POST_BACK, 10.56, POST_EDGE, 0.68, 3.21)
    foot = foot.edges(">Z and |Y").chamfer(0.20)
    foot = foot.edges(">Z and >Y").chamfer(0.18)
    # Lower gusset is below the PCB corner components.
    # Tie the gusset into both the USB face and the adjacent board seat.
    # This stays below the existing ledge height. Keep the rear rib inside
    # the guide in the lid which descends at y = 10.73.
    foot = foot.union(box(0.44, 2.38, 7.45, 10.8, 0.74, 2.88))
    foot = foot.union(
        box(2.16, 4.72, 8.97, 10.38, 0.74, 2.88).edges("|Z and <Y and <X").fillet(0.14)
    )
    # Quarter round on the inside of the upright. The tangent at 4.23
    # ends below the seat and the root clears the underside components.
    r = 1.35
    root = (
        cq.Workplane("YZ", origin=(0.44, 0, 0))
        .moveTo(9.21, 2.70)
        .lineTo(9.21, 2.88)
        .threePointArc((9.21 + r / 2**0.5, 4.23 - r / 2**0.5), (10.56, 4.23))
        .lineTo(10.80, 4.23)
        .lineTo(10.80, 2.70)
        .close()
        .extrude(1.94)
    )
    foot = foot.union(root)
    # A short return over each PCB corner. The underside rises both
    # inwards for printing and towards the rear for angled insertion.
    w = []
    for x in [0.43, 1.87]:
        z = 6.32 + 0.37 * x
        w.append(
            cq.Workplane("YZ", origin=(x, 0, 0))
            .polyline([(10.58, z), (11.25, z), (11.25, cap), (9.90, cap), (9.90, z + 0.68)])
            .close()
            .val()
        )
    lip = cq.Workplane().add(cq.Solid.makeLoft(w, ruled=True))
    t = t.union(pair(post.union(foot).union(lip)))
    # Recessed inner rim keeps the operating seam dark without touching the spring.
    t = t.union(pair(box(2.2, 14.95, 9.96, 10.82, 0.72, 1.24)))
    # Short pilots. Flat rear shoulders in the tray take cable thrust.
    for sign in (-1, 1):
        post = (
            cq.Workplane("XY", origin=(PIN_X, sign * PIN_Y, SEAT - 0.20))
            .ellipse(PIN_RX, PIN_RY)
            .extrude(1.04)
        )
        post = post.faces(">Z").edges().chamfer(0.16)
        t = t.union(post)
    for x in CATCHES:
        lug = rib(
            x - 2.42,
            x + 2.42,
            [
                (PAD - 0.2, 2.02),
                (PAD, 2.02),
                (SIDE + HOOK, 2.59),
                (SIDE + HOOK, 3.10),
                (PAD, 4.52),
                (PAD - 0.20, 4.52),
            ],
        )
        t = t.union(pair(lug))
        # Tool recess beside each catch. A sloping ceiling ends at the PCB support.
        u = x + (-5.4 if x < 40 else 5.4)
        t = t.cut(pair(box(u - 2.35, u + 2.35, 9.78, 11.50, -1, 5.1).edges("|Z").fillet(0.34)))
        buttress = rib(
            u - 2.5,
            u + 2.5,
            [(8.35, 0.72), (9.85, 0.72), (9.85, 3.12), (10.70, 4.08), (10.70, SEAT), (8.35, SEAT)],
        )
        t = t.union(pair(buttress))
    # Tie the two rear seats into the tool buttresses without narrowing the card path.
    t = t.union(pair(box(58.7, 68.55, 7.77, 9.70, 0.72, 4.32).edges("|Z").fillet(0.36)))
    return t


def hull(a, b, half, h, flat, knee, r1, r2):
    # Constant-draft tail with tangent blends at the top and the rear.
    p = along_x(-half, half, [(a, -1), (b, -1), (b, knee), (flat, h), (a, h)])
    for x, z, r in [
        (flat, h, 1.16 if h == H else 0.30),
        (b, knee, r1),
        (a, h, 1.10 if h == H else 0.28),
    ]:
        p = p.edges(cq.selectors.NearestToPointSelector((x, 0, z))).fillet(r)
    # Chain the rounds along the longitudinal rails.
    edges = [e for e in p.edges("|X").vals() if abs(e.Center().z - h) < 0.001]
    return p.newObject(edges).fillet(r2)


BUTTON_X = 10.98
SKIN = 0.62


def button_zone(c):
    # The lower edge of the side panel is the spring. All relief is internal.
    # A two-line skin, blended into the full-height wall and around the screw.
    recess = box(-0.13, 20.62, 10.3, 11.52, 0.50, 12.10).edges("|Y and >Z").fillet(3.20)
    recess = recess.edges(">Y").fillet(0.52)
    c = c.cut(pair(recess))
    # Relieve only the switch area. The front keys stay at full thickness.
    relief = box(3.84, 18.75, 11.32, OUT - SKIN, 0.50, 12.10).edges("|Y and >Z").fillet(2.2)
    c = c.cut(pair(relief.edges(">Y").fillet(0.18)))
    # Clear the seam under the spring to prevent rubbing the tray during travel.
    run = along_x(10.3, 14, [(3.85, 0), (21, 0), (21, 1), (20.20, 1.08), (4.25, 1.08), (3.85, 1.0)])
    c = c.cut(pair(run))
    # No external button perimeter or separate key. The upper ramp grows
    # into the inside of the case when printed roof down.
    nose = rib(
        BUTTON_X - 1.0,
        BUTTON_X + 1.0,
        [(11.01, 2.59), (11.01, 3.54), (11.79, 4.32), (11.96, 4.32), (11.96, 2.42), (11.45, 2.42)],
    )
    return (
        c.union(pair(nose))
        .union(badge("upload", BUTTON_X, OUT))
        .union(badge("reset", BUTTON_X, OUT))
    )


def cover():
    hi = cab_shell(hull)
    lo = cab_shell(hull, inner=True)
    hi = hi.cut(along_x(-14, 14, [(A + 0.80, H), (-2, H - 2.8 - A), (-2, 27), (A + 0.80, 27)]))
    hi = hi.cut(
        pair(
            rib(-2, 77, [(OUT - 0.78, H), (14, H - (14 - OUT + 0.78)), (14, 27), (OUT - 0.78, 27)])
        )
    )
    c = hi.cut(lo).intersect(box(-1, 76, -14, 14, FLOOR, 27))
    # Unbroken, constant-width pillars down to the base seam.
    c = c.cut(box(-2, 2, -JACK, JACK, -2, TOP + 13.41).edges("|X and >Z").fillet(0.22))
    c = c.cut(box(-0.13, 3, -11.52, 11.52, 0.40, 8.36))
    # A full-depth cab wall wraps both corners. Two internal keyways open
    # towards the floor, so the cover still lifts straight off. Ramp the
    # inner faces for roof-down printing, leaving 0.81 mm outside the keys.
    shoulder = rib(
        69.08,
        KEY_FACE,
        [(KEY_INNER, FLOOR), (KEY_INNER, 7.30), (SIDE, 7.78), (11.35, 7.78), (11.35, FLOOR)],
    )
    c = c.union(pair(shoulder))
    c = c.cut(pair(box(KEY_FACE, BI, 9.5, POCKET_Y, 0.6, HEEL_TOP + 0.26)))
    # Taper the entrance from 13.92 mm to 12.80 mm at the inside face.
    entry = (
        cq.Workplane("XY")
        .polyline([(74.12, -6.334), (B, -6.96), (76, -6.96), (76, 6.96), (B, 6.96), (74.12, 6.334)])
        .close()
        .extrude(4.20)
    )
    c = c.cut(entry)
    # The roof of the slot prints directly onto the tail wall (lid inverted).
    mouth = along_x(
        -7.31,
        7.31,
        [(73.39, 3.58), (74.65, 3.58), (B, 4.03), (B, 6.86), (74.30, 8.18), (73.39, 6.90)],
    )
    c = c.union(mouth)
    # Local nut clearance inside the sides, above the floor recesses.
    c = c.cut(
        pair(
            cq.Workplane("XY", origin=(0, 0, 0.50))
            .polyline(
                [
                    (15.77, 10.70),
                    (15.77, 11.10),
                    (16.28, 11.46),
                    (18.0, 11.46),
                    (18.55, 11.10),
                    (18.55, 10.70),
                ]
            )
            .close()
            .extrude(4.65)
        )
    )
    # Run-in clearance for the supplied fastener heads as the lid descends.
    c = c.cut(
        pair(
            rib(
                15.60,
                18.55,
                [(10.92, 0.5), (11.34, 0.5), (11.34, 22.72), (11.10, 23.12), (10.92, 23.12)],
            )
        )
    )
    c = button_zone(c)
    # Lands front and rear of each hidden post. Chamfer the initial
    # engagement and support the inward projection from the inverted lid.
    face_land = along_x(
        10.72,
        11.68,
        [
            (-0.36, 1),
            (POST_FRONT - FIT, 1),
            (POST_FRONT - FIT, 3.4),
            (0.12, 7.99),
            (-0.20, 8.48),
            (-0.36, 8.48),
        ],
    )
    face_land = face_land.edges("<Z and >X").chamfer(0.25)
    aft = rib(
        POST_BACK + FIT,
        3.65,
        [(10.73, 1.39), (10.73, 8.08), (11.64, 9.13), (11.74, 9.13), (11.74, 1), (11.12, 1)],
    )
    aft = aft.cut(
        along_x(10.50, 12, [(2, 3.32), (POST_BACK + FIT, 3.32), (2.93, 8.10), (2.93, 10), (2, 10)])
    )
    aft = aft.edges("<Z and <X").chamfer(0.20)
    c = c.union(pair(face_land)).union(pair(aft))
    # Keep both edge stops beyond the free end of the tilted PoE board
    # throughout the vertical closing stroke. They land over the rear tray
    # pads, leaving 0.04 mm above a nominal board at its outer edge.
    shoulder = rib(
        52.40,
        55.25,
        [
            (SIDE + 0.15, 5.72),
            (SIDE, 5.72),
            (9.94, 6.88),
            (9.94, 7.16),
            (SIDE, 8.54),
            (SIDE + 0.15, 8.54),
        ],
    )
    c = c.union(pair(shoulder))

    # Hidden detents with two lines of plastic behind the pocket.
    for x in CATCHES:
        bead = rib(
            x - 3.1,
            x + 3.1,
            [(SIDE + 0.20, 1.0), (LIP, 1.0), (LIP, 2.18), (SIDE, 2.52), (SIDE + 0.20, 2.52)],
        )
        c = c.union(pair(bead))
        pocket = rib(
            x - 2.95,
            x + 2.95,
            [
                (LIP - 0.16, 1.99),
                (SIDE + DEPTH, 2.54),
                (SIDE + DEPTH, 3.40),
                (SIDE, 4.38),
                (LIP - 0.16, 4.38),
            ],
        )
        c = c.cut(pair(pocket))
        entry = rib(
            x - 3.2,
            x + 3.2,
            [(LIP - 0.1, 0.85), (LIP + 0.54, 0.85), (LIP, 1.55), (LIP - 0.1, 1.55)],
        )
        c = c.cut(pair(entry))
        u = x + (-5.4 if x < 40 else 5.4)
        cam = rib(
            u - 2.28,
            u + 2.28,
            [(11.35, 1), (11.10, 1), (10.88, 1.58), (10.88, 3.02), (11.12, 3.58), (11.35, 3.58)],
        )
        c = c.union(pair(cam))
    c = train(c)
    return c


def bed(obj, flip=False):
    if flip:
        obj = obj.rotate((0, 0, 0), (1, 0, 0), 180)
    bb = obj.val().BoundingBox()
    return obj.translate((-bb.xmin, -bb.ymin, -bb.zmin))
