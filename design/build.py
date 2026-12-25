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


def blue_regions(is_cover):
    """Use shared layer boundaries for both halves, with the cover roof down."""

    def band(lo, hi):
        return md.Manifold.cube((80, 30, hi - lo)).translate((-1, -1, lo))

    blue = band(2.48, 8.84)
    if not is_cover:
        return blue
    blue += band(14.72, 19.04)

    def logo(width):
        # Flip Y in bed space. Preserve winding for Manifold's positive fill.
        return md.CrossSection([r[::-1] * [1, -1] for r in rings(width)])

    y = OUT + RISE
    blue += logo(27.5).extrude(1.44).translate((26.9, y, -1))
    side = logo(SIDE_WIDTH).offset(0.015, md.JoinType.Miter)
    x = SIDE_X - A
    mark = side.extrude(1.46).rotate((90, 0, 0)).translate((x, y + 13.22, H - SIDE_Z))
    return blue + mark + mark.rotate((0, 0, 180)).translate((2 * x, 2 * y, 0))


def split_colours(path, is_cover):
    """Export a registered mesh pair for slicers that support multipart models."""
    m = tm.load_mesh(path)
    assert m.is_volume and m.body_count == 1
    solid = md.Manifold(md.Mesh(m.vertices.astype("float32"), m.faces.astype("uint32")))
    assert solid.status() == md.Error.NoError
    blue, yellow = solid.split(blue_regions(is_cover))
    assert abs((blue ^ yellow).volume()) < 1e-5
    assert abs(solid.volume() - blue.volume() - yellow.volume()) < 1e-4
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
        split_colours(path, flip)
        print(name, round(obj.val().Volume() / 1000, 3), "cm³")
    print("Exports written to", OUTPUT)


if __name__ == "__main__":
    main()
