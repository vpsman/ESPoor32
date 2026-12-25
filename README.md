# ESPoor32

A 3D-printable, two-piece enclosure for the **Waveshare ESP32-S3-POE-ETH** with its PoE HAT. The yellow and blue body takes its cues from the Dutch VIRM double-decker. Both decks of windows vent the case, even when it sits flat on a desk.

![ESPoor32 CAD render showing the sloped cab, two rows of window vents and blue NS emblems](docs/cab.jpg)

**[Open the A1 mini project](print/ESPoor32-A1-mini-PLA.3mf)** · [Print in one colour](#print-in-one-colour) · [Assembly guide](docs/assembly.md) · [Edit the design](#edit-the-design)

> **Print-tested · V22** — This version has been printed, assembled and reported to work well with the board and PoE HAT. No measured thermal or wireless results are available. All illustrations are CAD renders.

## Hardware and fit

- [Waveshare ESP32-S3-POE-ETH, SKU 28771](https://docs.waveshare.com/ESP32-S3-ETH), with the supplied HAT and fasteners. The model allows for the HAT rising slightly at the end away from Ethernet.
- No extra pin headers or camera. The two halves snap together without additional screws.
- Overall size **76.2 × 25.2 × 25.4 mm**, including the raised details.

Ethernet and USB-C share the flat end. The microSD card slides into a guided slot under the cab. Press the raised circular arrow for **RESET** or the upward arrow on the opposite side for **BOOT**. Both are near the Ethernet end.

![Ethernet and USB-C openings at the flat end, with the circular RESET arrow on the side](docs/ports.jpg)

## Print in two colours

1. Download the [3MF](print/ESPoor32-A1-mini-PLA.3mf) and open it as a **project** in Bambu Studio. The project was saved and tested with **2.9.2.65**. If an older version offers to import geometry only, update Bambu Studio and reopen the project to keep the colour assignments and print settings.
2. Select an A1 mini with a 0.4 mm nozzle and textured PEI plate. Map filament **1 to yellow PLA** and **2 to blue PLA** on the AMS Lite. Check the spool labels before printing.
3. Keep both parts on the plate at 100%, with the roof and tray floor down. Slice **by layer** so the small PCB hooks have time to cool. Leave the prime tower enabled.

| Reference slice | A1 mini · Generic PLA |
| --- | --- |
| Temperatures | 220 °C nozzle, 65 °C textured PEI plate |
| Layers | 0.20 mm first layer, then 0.12 mm |
| Walls and infill | 4 walls, Arachne, 70% minimum bead width, 20% gyroid infill |
| First layer | 25 mm/s walls, 45 mm/s infill, 0.10 mm elephant foot compensation |
| Speeds | 45 mm/s outer walls, 60 mm/s inner walls, 22 mm/s bridges |
| Solid surfaces | 50 mm/s internal solid infill and top surfaces |
| Shell | 5 top and 5 bottom layers, 0.8 mm minimum top thickness |
| Travel | Avoid crossing walls enabled |
| Supports and brim | Both off |
| Time and colour changes | About 3 h 33 min, 39 changes |
| Filament | 25.46 g yellow and 12.17 g blue, including purging and the prime tower |

The two finished parts account for about **10.8 g** of the estimated **37.63 g** total. The blue side emblems account for most of the colour changes. Your slicer and flushing settings may give different estimates.

## Print in one colour

To keep the tuned settings in Bambu Studio, open the [3MF](print/ESPoor32-A1-mini-PLA.3mf) as a project, remove both objects from the plate and import [Cover.stl](print/Cover.stl) and [Tray.stl](print/Tray.stl) as **two separate objects**. Both meshes are in millimetres and already oriented for printing. Assign both to the same PLA filament, turn off the prime tower and arrange them side by side. Check that the slice preview shows zero filament changes.

The one-colour reference slice for the A1 mini estimates **1 h 41 min** and **10.78 g of PLA**. For other slicers, start with the two STLs and the settings above. The side emblems remain raised. The roof emblem and window bands are colour details and disappear in a single colour.

## After printing

For either print option, let the plate cool, then lift each part by the solid ends. Follow the [assembly guide](docs/assembly.md) to test the catches and install the board.

## Edit the design

The [cover](cad/Cover.step) and [tray](cad/Tray.step) STEP solids share the assembled origin. For parametric edits, start with [case.py](design/case.py) for the fit and catches, [train.py](design/train.py) for the cab details and vents, and [build.py](design/build.py) for the colour boundaries.

The pinned dependencies require **Python 3.12–3.14**. The build was tested with Python 3.13. From the project root, activate a virtual environment and run

```sh
python -m pip install -r design/requirements.txt
python design/build.py
python design/check.py
```

The build writes STEP solids, single-colour STLs and aligned yellow and blue STL pairs to `build/`. To use a colour pair, import both files for that half together as one multipart object. The supplied 3MF stays unchanged. The checks sample layer continuity, catch motion, tray alignment and clearance for the card and cable plug. They cannot predict printed strength or button feel.

## Licence and credits

The original ESPoor32 design, code, documentation and renders are available under the [MIT licence](LICENSE). ESPoor32 is an independent project with no affiliation to Nederlandse Spoorwegen, Waveshare or Bambu Lab.

[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nederlandse_spoorwegen_logo.svg) lists the [NS emblem](design/ns.svg) as public domain for copyright purposes. The emblem appears in the models and renders and remains a trademark of Nederlandse Spoorwegen. The MIT licence grants no rights to third-party trademarks.

The 3MF uses printer and filament settings and machine G-code templates from the [Bambu Studio 2.9.2.65 profiles](https://github.com/bambulab/BambuStudio/tree/v02.09.02.65/resources/profiles/BBL). The ESPoor32 MIT licence does not extend to those third-party materials. See the [upstream repository licence](https://github.com/bambulab/BambuStudio/blob/v02.09.02.65/LICENSE).
