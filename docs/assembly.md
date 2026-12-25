# Fitting the board

[ESPoor32](../README.md) · V25 Eco

Use a matching V25 Eco cover and tray. The tray’s rear key blocks beside the microSD slot must fit into the pockets inside the cab.

Disconnect Ethernet and USB-C and remove the microSD card. Leave the PoE HAT attached with its original screws. The **flat end** of the case holds the ports. The **cab** is the sloped end over the microSD slot.

<img src="assembly.jpg" alt="Exploded view of the cover, simplified board with the PoE HAT above it, and tray. The Ethernet end is on the left." width="560">

## Print checks

In Preview, inspect the entire first layer of both the roof and tray for gaps or doubled lines, especially around the roof emblem. Watch the first layer at the two notches in the emblem and stop if the nozzle drags on a ridge. After the plate cools, check these spans for drooping strands.

| Part | Feature | Print height |
| --- | --- | --- |
| Chassis | microSD guide | 3.80 mm |
| Chassis | USB-C divider | 5.24 mm |
| Cab | Side windows near the cab | 6.68 mm |
| Cab | Windscreen sill | 9.64 mm |

## Before assembly

Check the two hooks at the Ethernet end and the small locating pins near the cab. Look for raised seam blobs beside USB-C, at the inner rear corner of each front post and on the rear key blocks and their pockets. Remove only loose strands or excess blobs. Leave the locating faces intact.

Close and [open](#opening-the-case) the empty case. Both cab corners should sit level with the blue stripe without the plastic whitening or splitting. If it binds, check for debris and misalignment before pressing further.

## Install the board

1. Hold the board with the PoE HAT up and USB-C below Ethernet. Raise the card end about 15–20° and slip the Ethernet end under the two front hooks.
2. Centre the two rear mounting holes over the locating pins. Lower the board onto its seats. If the holes miss the pins, lift the board and reposition it. Sliding the board sideways can break a pin.
3. Lower the cover straight down, lining up the Ethernet opening and the cab. The two short internal stops should pass just beyond the free end of the HAT. If the cover rocks or touches the HAT, stop and check alignment. Do not bend the HAT down.
4. Press the side walls near the four catches until the seam closes. With the cables still disconnected, gently turn the case over. Check for rattling or movement at the ports. If the board shifts, reopen the case and check that both front hooks and both rear pins are engaged. Test RESET and BOOT separately, supporting the case away from the opposite button. Each should click and release freely.
5. Insert the microSD card under the cab, label towards the underside of the case. The tray guides the card to the socket. Use the wide underside recess to reach the card edge. Check that the card slides out again without catching.
6. Connect the cables you need and check that each plug seats fully.

Use the case indoors in a dry location and keep the vents clear. PLA can soften under sustained heat, especially at the clips. Check the case temperature under your intended PoE load against the heat resistance of your specific filament before leaving it in service. Compare the 2.4 GHz connection with the cover on and off at the installation site, keeping the board orientation fixed.

## Opening the case

![Blue underside with four narrow rectangular release slots and a larger microSD recess at the right](underside.jpg)

Disconnect both cables and remove the card. The four narrow openings along the long edges are the clip releases. The large cut-out on the right is for the card.

1. Insert the tip of a small flat tool, about 3 mm wide and 0.6 mm thick, into a release slot. Limit insertion to about 3 mm.
2. Tilt the handle gently towards the centre of the tray so the tip pushes the cover wall out. Lift that edge just enough to clear the catch.
3. Repeat at the other slots and lift the cover straight off. Avoid pulling on the window bars or sliding the tray out through the port end.
4. To remove the board, lift the card end clear of the locating pins before easing the Ethernet end out of the hooks.
