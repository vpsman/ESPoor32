# ESPoor32 · VIRM V25 Eco

A two-piece enclosure for the **Waveshare ESP32-S3-POE-ETH** with its PoE HAT, inspired by the Dutch VIRM double-decker. Two rows of open windows provide ventilation. The yellow cab wraps around the microSD slot and meets the blue tray along the bottom edge.

**[A1 mini AMS Lite project](print/ESPoor32-A1-mini-PLA.3mf)** · [Assembly guide](docs/assembly.md) · [Print in one colour](#print-in-one-colour) · [Edit the design](#edit-the-design)

![The VIRM cab with a blue roof, yellow NS emblem, recessed lights and a guided card opening](docs/cab.jpg)

**Prototype** — V25 Eco has passed digital assembly and slicer checks. Physical fit, temperature under PoE load and 2.4 GHz performance remain unverified. All illustrations are CAD renders.

## Hardware and fit

- [Waveshare ESP32-S3-POE-ETH, SKU 28771](https://docs.waveshare.com/ESP32-S3-ETH), with the supplied HAT and fasteners. The model allows for the HAT rising slightly at the end away from Ethernet.
- No extra pin headers or camera. The two halves snap together without additional screws.
- Overall size **76.2 × 25.2 × 25.4 mm**, including the raised details.

Ethernet and USB-C share the flat end. The microSD card slides into a guided slot under the cab. Press the raised circular arrow for **RESET** or the upward arrow on the opposite side for **BOOT**. Both are near the Ethernet end.

![Ethernet and USB-C openings at the flat end, with the circular RESET arrow on the side](docs/ports.jpg)

## Print in two colours

1. Download the [3MF](print/ESPoor32-A1-mini-PLA.3mf) and open it as a **project** in Bambu Studio. A geometry-only import discards the colour and print settings.
2. Select an A1 mini with a 0.4 mm nozzle and textured PEI plate. Map AMS Lite filament **1 to yellow PLA** and **2 to blue PLA**. Check the spool labels.
3. Print both parts together by layer at 100% scale, roof and tray floor down. Keep the prime tower enabled, with supports and brim off.
4. Keep the supplied placement and [print settings](#print-settings). Auto-arranging or resetting the profile can introduce gaps around the roof emblem or repeated infill paths.

![Blue bands around both decks of windows with raised yellow wheels above the blue tray](docs/side.jpg)

The raised wheels share the yellow body colour and the tray prints entirely in blue. Bambu Studio 2.9.2.65 estimates **4 h 41 min, 70 filament changes and 56 g** for this plate. That includes 33.2 g yellow and 22.8 g blue. About 11.25 g goes into the parts. Filament profiles and flushing settings affect the totals.

## Print in one colour

1. Open the same [3MF](print/ESPoor32-A1-mini-PLA.3mf) as a project. Keep the supplied profile, object settings and placement.
2. In **Objects**, set **VIRM Chassis** and **VIRM Cab** to filament **1**. Expand **VIRM Cab** and check that both `Cover - NS yellow` and `Cover - NS blue` also use filament **1**. Use your chosen PLA for that slot.
3. Disable the prime tower, slice and confirm **zero filament changes** in Preview. Bambu Studio 2.9.2.65 estimates **1 h 33 min and 11.3 g** for this setup.

The openings, door outlines, side emblems and wheels remain. The roof emblem, stripes and central lamp rely on colour.

## Print settings

The [3MF](print/ESPoor32-A1-mini-PLA.3mf) includes these settings for both colour options.

| Setting | A1 mini · 0.4 mm nozzle · PLA |
| --- | --- |
| Base presets | `0.12mm High Quality @BBL A1M` with `Generic PLA @BBL A1M` |
| Quality (Advanced) | Enable **Avoid crossing wall** (`reduce_crossing_wall`) |
| Placement | Both parts rotated 1° around Z, 100% scale, print by layer |
| Layers | 0.20 mm first layer, then 0.12 mm. On the cover only, use 0.20 mm layers between print heights 8.24 and 18.44 mm, then return to 0.12 mm. |
| Walls | Four walls, 0.44 mm inner wall line width, Arachne with 70% minimum bead width |
| Shells | Five top and five bottom layers, 0.80 mm minimum top thickness |
| Infill | 20% gyroid, 72° for VIRM Cab (cover) and 43° for VIRM Chassis (tray) |
| First layer | 25 mm/s walls, 45 mm/s infill, 0.10 mm elephant foot compensation |
| Speeds | 45 mm/s outer walls, 60 mm/s inner walls, 180 mm/s sparse infill, 50 mm/s internal solid infill and top surfaces, 22 mm/s bridges |
| Temperatures | 220 °C nozzle, 65 °C textured PEI plate |
| Supports and brim | Both off |

### Single-colour STL files

Import [Cover.stl](print/Cover.stl) and [Tray.stl](print/Tray.stl) as separate objects in millimetres. Both already face the bed correctly. Apply the rotation and settings above, assign one PLA filament and disable the prime tower. The STL meshes were slice-tested in Bambu Studio 2.9.2.65 using the supplied project’s placement and profile. Other slicers remain untested.

## After printing

Let the plate cool and lift both parts by the solid ends. Follow the [assembly guide](docs/assembly.md) to check the bridges, test the catches and install the board.

## Edit the design

The [cover](cad/Cover.step) and [tray](cad/Tray.step) STEP solids share the assembled origin. For parametric edits, see [case.py](design/case.py) for fit and catches, [cab.py](design/cab.py) for the nose, [train.py](design/train.py) for details and vents, and [build.py](design/build.py) for the colour boundaries.

The pinned dependencies require **Python 3.12–3.14**. The build was tested with Python 3.13. From the project root, activate a virtual environment and run

```sh
python -m pip install -r design/requirements.txt
python design/build.py
python design/check.py
```

The build writes STEP solids and bed-oriented STLs to `build/`. For a two-colour rebuild, import `Cover-yellow.stl` and `Cover-blue.stl` together as one multipart object. Import `Tray.stl` separately and assign it blue. The build leaves the supplied 3MF and its slicer settings unchanged.

The checks sample layer continuity, catch motion, tray alignment, cover travel past a simplified tilted HAT and clearance for the card and cable plug. They cannot predict printed strength or button feel.

## Licence and credits

The original ESPoor32 design, code, documentation and renders are available under the [MIT licence](LICENSE). ESPoor32 is an independent project with no affiliation to Nederlandse Spoorwegen, Waveshare or Bambu Lab.

[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nederlandse_spoorwegen_logo.svg) lists the [NS emblem](design/ns.svg) as public domain for copyright purposes. The emblem appears in the models and renders and remains a trademark of Nederlandse Spoorwegen. The MIT licence grants no rights to third-party trademarks.

The 3MF uses printer and filament settings and machine G-code templates from the [Bambu Studio 2.9.2.65 profiles](https://github.com/bambulab/BambuStudio/tree/v02.09.02.65/resources/profiles/BBL). The ESPoor32 MIT licence does not extend to those third-party materials. See the [upstream repository licence](https://github.com/bambulab/BambuStudio/blob/v02.09.02.65/LICENSE).
