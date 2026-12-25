"""Generate assembled STEP solids and bed-oriented STL meshes under build/."""

from pathlib import Path

import manifold3d as md
import trimesh as tm
from case import OUT, A, H, bed, cover, tray
from emblem import SIDE_WIDTH, SIDE_X, SIDE_Z, rings
from marks import RISE
from OCP.IFSelect import IFSelect_RetDone
from OCP.StepBasic import StepBasic_Product
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer
from OCP.TCollection import TCollection_HAsciiString

if not __debug__:
    raise SystemExit("Run without Python optimisation so the geometry checks are enabled.")

OUTPUT = Path(__file__).resolve().parents[1] / "build"


def blue_regions():
    """Split the two filaments in print coordinates. Lay out the livery upright."""
    M = md.Manifold
    cap = M.cube((80, 30, 3.36)).translate((-1, -1, -1))

    def panel(coords, depth=30):
        # XZ silhouette, mirrored to both sides by extrusion through the shell.
        profile = md.CrossSection([coords])
        if profile.is_empty():
            profile = md.CrossSection([coords[::-1]])
        return profile.extrude(depth).rotate((90, 0, 0)).translate((0, depth / 2, 0))

    # Vestibules are half a deck below the upper saloon.
    belt = panel(
        [
            (4.9, 11.44),
            (14.6, 11.44),
            (19.39, 16.72),
            (43.62, 16.72),
            (48.42, 11.44),
            (58.11, 11.44),
            (58.11, 17.92),
            (4.9, 17.92),
        ]
    )
    belt += panel([(17.8, 6.52), (45.22, 6.52), (45.22, 11.08), (17.8, 11.08)])
    # Blue cab mask with upswept cheeks and central marker lamp.
    bib = panel(
        [
            (56.65, 26.5),
            (56.65, 22.86),
            (58.2, 18.16),
            (63.4, 18.16),
            (68.5, 13.43),
            (69.60, 12.86),
            (71.4, 12.4),
            (77, 12.4),
            (77, 26.5),
        ]
    )
    lamp = M.cylinder(11, 1.08, 1.08, 48).rotate((0, 90, 0)).translate((67, 0, 14.12))
    belt += bib - lamp
    # The upper stripe runs across the full car, in a single filament.
    belt += M.cube((80, 30, 22.36 - 17.92)).translate((-1, -15, 17.92))
    # Coupler surround above the card slot.
    coupling = md.CrossSection(
        [[(-4.60, 3.4), (4.60, 3.4), (5.38, 8.15), (5.02, 8.56), (-5.02, 8.56), (-5.38, 8.15)]]
    )
    belt += coupling.extrude(5).rotate((90, 0, 90)).translate((72, 0, 0))
    # Stop blue at the lower window band. The wheels stay yellow.
    belt -= M.cube((80, 30, 7.52)).translate((-1, -15, -1))
    y = OUT + RISE
    blue = cap + belt.rotate((180, 0, 0)).translate((-A, y, H))
    crest = md.CrossSection([r[::-1] * [1, -1] for r in rings(27.5)])
    blue -= crest.extrude(1.44).translate((33.6, y, -1))
    side = md.CrossSection([r[::-1] * [1, -1] for r in rings(SIDE_WIDTH)]).offset(
        0.015, md.JoinType.Miter
    )
    x = SIDE_X - A
    mark = side.extrude(1.46).rotate((90, 0, 0)).translate((x, y + 13.22, H - SIDE_Z))
    return blue + mark + mark.rotate((0, 0, 180)).translate((2 * x, 2 * y, 0))


def split_colours(path):
    """Export a registered mesh pair for slicers that support multipart models."""
    m = tm.load_mesh(path)
    assert m.is_volume and m.body_count == 1
    solid = md.Manifold(md.Mesh(m.vertices.astype("float32"), m.faces.astype("uint32")))
    assert solid.status() == md.Error.NoError
    blue, yellow = solid.split(blue_regions())
    assert abs((blue ^ yellow).volume()) < 1e-5
    assert abs(solid.volume() - blue.volume() - yellow.volume()) < 1e-3
    for colour, part in [("yellow", yellow), ("blue", blue)]:
        data = part.to_mesh()
        mesh = tm.Trimesh(data.vert_properties[:, :3], data.tri_verts, process=False)
        assert mesh.is_volume
        mesh.export(OUTPUT / f"{path.stem}-{colour}.stl")


def export_step(obj, name):
    """Give the single part a stable name in the importing CAD application's tree."""
    writer = STEPControl_Writer()
    if writer.Transfer(obj.val().wrapped, STEPControl_AsIs) != IFSelect_RetDone:
        raise RuntimeError(f"STEP transfer failed for {name}")
    model = writer.Model()
    entities = (model.Value(i) for i in range(1, model.NbEntities() + 1))
    (product,) = (e for e in entities if isinstance(e, StepBasic_Product))
    label = TCollection_HAsciiString(f"ESPoor32 {name}")
    product.SetId(label)
    product.SetName(label)
    if writer.Write(str(OUTPUT / f"{name}.step")) != IFSelect_RetDone:
        raise OSError(f"STEP export failed for {name}")


def main():
    OUTPUT.mkdir(exist_ok=True)
    base, lid = tray(), cover()
    assert base.intersect(lid).val().Volume() < 1.0e-6
    for name, obj, flip in [("Tray", base, False), ("Cover", lid, True)]:
        assert len(obj.solids().vals()) == 1 and obj.val().isValid()
        export_step(obj, name)
        path = OUTPUT / f"{name}.stl"
        bed(obj, flip).val().exportStl(
            str(path), tolerance=0.015, angularTolerance=0.09, relative=False
        )
        if flip:  # The tray is solid blue.
            split_colours(path)
        print(name, round(obj.val().Volume() / 1000, 3), "cm³")
    print("Exports written to", OUTPUT)


if __name__ == "__main__":
    main()
