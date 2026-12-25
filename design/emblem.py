"""NS mark from https://commons.wikimedia.org/wiki/File:Nederlandse_spoorwegen_logo.svg"""

from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
from fontTools.pens.recordingPen import RecordingPen
from fontTools.svgLib.path import parse_path

SIDE_X, SIDE_Z, SIDE_WIDTH = 31.525, 13.82, 9.6


def rings(width):
    """Scale and centre the two contours of the supplied 51.2 by 20 mark."""
    p = RecordingPen()
    parse_path(ET.parse(Path(__file__).with_name("ns.svg")).find(".//{*}path").get("d"), p)
    contours = []
    for op, args in p.value:
        if op == "moveTo":
            pts = [np.array(args[0])]
        if op == "lineTo":
            pts.append(np.array(args[0]))
        if op == "curveTo":
            a, b, c, d = pts[-1], *np.array(args)
            for u in np.linspace(0.2, 1, 5):
                v = 1 - u
                pts.append(a * v**3 + 3 * b * v * v * u + 3 * c * v * u * u + d * u**3)
        if op == "closePath":
            if np.allclose(pts[-1], pts[0]):
                pts.pop()
            contours.append((np.array(pts) - [25.6, 10]) * [width / 51.2, -width / 51.2])
    return contours
