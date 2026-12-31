English | [日本語](README_ja.md)

# PCB data for GOTOKU-55

This folder has two boards. Both are modified versions of open hardware designs by others.

| Folder | Board | Based on | License |
|---|---|---|---|
| [hro](hro/) | GOTOKU PCB V2, the main board | Ploopy Madromys R1.001, the main board of the Ploopy Adept trackball ([ploopyco/adept-trackball](https://github.com/ploopyco/adept-trackball)) | CERN-OHL-S-2.0 |
| [sensor2-breakout](sensor2-breakout/) | Breakout board for the second sensor | [jfedor2/pmw3360-breakout](https://github.com/jfedor2/pmw3360-breakout) | CC0 1.0 |

[lib](lib/) has the footprints of the two FFC connectors. [tools](tools/) has the scripts that check the data.

**These boards are NOT official products of Ploopy or of jfedor2. Do not ask them for support.**

The rest of this file is about GOTOKU PCB V2. The breakout board is described in [sensor2-breakout/README.md](sensor2-breakout/README.md).

## GOTOKU PCB V2

This is a modified version of the Ploopy Madromys PCB (R1.001), the main board of the Ploopy Adept trackball.
The goal is to order the board with assembly (PCBA) from JLCPCB, so that no hand soldering is needed for the small parts.

V2 is not built and not tested yet.
An earlier version (V1) was ordered once and was not published. In V1 the opening for the optical sensor was too small because of a mistake in the conversion. After the opening was enlarged by hand, the V1 board worked. V2 has the correct opening in the data, but no board has been made from this data yet.

## This board alone is not a complete trackball

JLCPCB assembles all parts in the BOM except the optical sensor. You need to get these parts yourself and solder the sensor by hand.

- The optical sensor PMW3360DM-T2QU and the lens LM19-LSI

## Files

The board data is in [hro](hro/). The board uses the USB-C connector HRO TYPE-C-31-M-12 (LCSC C165948) instead of the JAE connector of the original board. See "USB-C connector" below.

The folder [hro](hro/) has these files.

- `Madromys-hro.kicad_pcb` is the board data for KiCad.
- `Madromys-hro-gerber.zip` is the Gerber and drill data.
- `Madromys-hro-BOM-JLC.csv` and `Madromys-hro-CPL-JLC.csv` are the BOM and the placement file for JLCPCB assembly.
- `Madromys-hro-gerber-preview.png` is a preview image of the Gerber data.
- `Madromys-sensor2-area-before-after.png` and `Madromys-usb-area-orig-vs-hro.png` show the changed areas before and after the change.

## Ordering at JLCPCB

- 4 layers, 0.8 mm thickness
- Assemble top side
- Upload the BOM and the CPL file in [hro](hro/).

The optical sensor (PMW3360DM-T2QU) has no LCSC number in the BOM, so JLCPCB does not assemble it.

The package of the switch D2LS-21 (LCSC C3823622) is not listed on the JLCPCB part page. Check the position and the direction of the switches in the placement preview before you order.

## Connector for a second sensor

This connector is for a second PMW3360 on the modified breakout board in [sensor2-breakout](sensor2-breakout/). The two boards are connected with a flat cable (FFC).
In the dual-sensor GOTOKU-55, the second sensor reads the ball from the back.

| Item | Value |
|---|---|
| Designator | S2.J.1 |
| Part | JUSHUO AFA07-S08FCA-00 (LCSC C262714) |
| Type | FFC/FPC connector, 1.0 mm pitch, 8 pins, contacts on the bottom, slide lock, 2.5 mm high |
| Place | Right of the optical sensor, where LED.D.1 was. The cable goes in from the side of the RP2040. |

| Pin | Signal | RP2040 |
|---|---|---|
| 1 | GND | |
| 2 | 3V3 | |
| 3 | CS2 | GPIO12 (was the LED data line) |
| 4 | MISO | GPIO0 |
| 5 | MOSI | GPIO7 |
| 6 | SCLK | GPIO2 |
| 7 | Not connected | |
| 8 | GND | |

- MISO, MOSI and SCLK are shared with the first sensor. The new traces start at the pads of the first sensor (MOS.U.2 pins 12, 11 and 10) and run on the bottom layer to the connector.
- Pin 7 is MOTION on the breakout board. It is not connected on this board, because GPIO12 is the only free GPIO.
- The breakout board uses the same pin numbers. Pin 1 must connect to pin 1.
- The footprint was made from the manufacturer drawing. See `tools/make_ffc_footprints.py` and [lib](lib/).

Cable

- Use an FFC with 1.0 mm pitch, 8 pins and 0.3 mm thickness.
- An FFC has the contacts on the same side at both ends ("same side") or on opposite sides ("reverse"). Which one you need depends on how the cable is bent in the case. Get both types and use the one that connects pin 1 to pin 1.
- Measure the length in the case.

Firmware

- CS2 must be high before the first sensor is used. After a reset, GPIO12 is pulled down inside the RP2040. Then the second sensor is selected, and both sensors drive MISO at the same time.
- Do not connect the second sensor when you use the official firmware. Use a firmware that sets GP12 high at start.

Ordering

- Check the position and the direction of S2.J.1 in the placement preview. In the CPL file, the position is the center of the pads and the rotation is the rotation of our footprint. The footprint of JLCPCB may use another origin or rotation.
- The connector is 2.5 mm high. The space between the board and the case top, or the floor of the BTU arm, is about 4 mm. This value is estimated from the STL files of the case.

`hro/Madromys-sensor2-area-before-after.png` shows the area around the connector before and after the change.

## Changes from the original

The original data is the Altium project in [ploopyco/adept-trackball](https://github.com/ploopyco/adept-trackball) (`hardware/electronics/PCBs/Madromys`, commit `2ec4576`).
Only the PCB was converted. The schematic was not converted. See the original schematic PDF for the circuit.

### Conversion from Altium to KiCad

The board was converted with the Altium importer of KiCad 7.
These fixes were needed after the conversion.

- The opening for the optical sensor is a cutout of 8.6 x 17.7 mm. In the Altium data, this shape is the outline of the sensor footprint on the "Board Outline" layer. The lens goes through this opening.
- The two locating holes of the USB-C connector are now non-plated holes. In the Altium data they are marked as plated, but they have no copper and no net.
- 10 very short broken arcs in the copper were replaced with straight segments.
- The board thickness is set to 0.8 mm. This value comes from the Altium layer stack.

### Parts that are not mounted

These parts are marked as "DNP" (do not populate). They are removed from the BOM and the CPL file. Their pads stay on the board.

| Designator | Part | Reason |
|---|---|---|
| USB.R.12, USB.R.14 | 10k resistor on CC1 and CC2 | The original uses two 10k resistors in parallel on each CC line. This board uses one 5.1k resistor instead. |
| MCU.J.1 | 2-pin header | No header is mounted, same as the original product. The two holes are used to start the bootloader. See below. |

### Removed parts

The LED circuit was removed from the board, with its pads and traces, to make room for the connector for a second sensor.

- LED.D.1, LED.D.3 (addressable RGB LEDs)
- LED.C.20, LED.C.23, LED.R.9, LED.R.16 (capacitors and resistors for the LEDs)

The copper pour was not refilled. Clearance was cut only around the new copper, so everywhere else the pour is the same as in the Altium data.
Where the removed traces were, the pour now has empty channels. They have no effect on the circuit.

### Why the LEDs were removed

- The official firmware does not enable the LED feature (rgblight). The configuration file still has settings for 3 LEDs and for animations, so an illumination feature may have been planned. The board has only 2 LEDs.
- The LEDs run on 5 V (V_USB), but the data signal comes from the RP2040 at 3.3 V. This leaves only a small margin to the voltage that this type of LED needs to read a high level, so the LEDs may not work as expected.
- The removed parts are all cheap, so removing them does not reduce the cost much.
- GPIO12, the data line of the LEDs, is now CS2 of the connector for a second sensor.

### Changed values and substitute parts

| Designator | Original | This board |
|---|---|---|
| USB.R.13, USB.R.15 | 10k 1% | 5.1k 1% (one resistor for each CC line) |
| USB.Z.1 | IP4220CZ6 (ESD protection) | SRV05-4 (LCSC C384887). Same pinout. |
| REG.U.4 | AP2204K-1.8 | AP2112K-1.8 (LCSC C176944). Same pinout. |
| MCU.Y.1 | RH100-12.000-16-3030 (12 MHz, 16 pF) | X322512MSB4SI (12 MHz, 20 pF, LCSC C9002). The load capacitors stay at 18 pF. |

REG.C.15 (100 pF) is marked as "not fitted" in the BoM variant of the original project.
On this board it is mounted.

Other passive parts were replaced with common LCSC parts of the same value and size.

### Silkscreen

- The board name "Madromys R1.001 / August 2023" was changed to "GOTOKU PCB V2".
- The label "MCH.FID.1" was hidden.
- A logo and a notice of the modification were added on the top side.

### USB-C connector

The JAE DX07S016JA1R1500 (LCSC C3197885) of the original board was replaced with the HRO TYPE-C-31-M-12 (LCSC C165948). The HRO connector is slightly cheaper at JLCPCB, but it has a different pad layout.

- The connector footprint was replaced with `USB_C_Receptacle_HRO_TYPE-C-31-M-12` from the KiCad library. The position and the direction are the same as the original connector.
- The D+, D-, CC1, CC2 and VBUS traces near the connector were changed to fit the new pads.
- One VBUS via was moved, and one GND via under the connector was removed.
- The copper pour was cleared around the new traces and pads.

The connections and the clearances near the connector were checked with a script. The boards of V1 with this connector worked over USB.
`hro/Madromys-usb-area-orig-vs-hro.png` shows the area around the connector with the JAE connector and with the HRO connector.

A DRC with KiCad 7 was run on 2026-12-30. The changes of V2 caused no new violations. The remaining violations were already in the data converted from Altium, for example copper pour clearances of 0.2 mm against the KiCad rule of 0.3 mm.

## How the fabrication data is checked

The scripts in [tools](tools/) check the Gerber and drill files against the original Altium file.
They read the Altium file directly and do not use KiCad, so mistakes in the conversion can be found.

- `verify_fab.py` compares the board outline, the cutouts and all drill holes.
  The "Board Outline" layer of the Altium file, including the outlines inside footprints, is used as the board outline.
- `edge_clearance.py` reports the distance from copper on all layers to the sensor cutout.
- `export.sh` exports the Gerber and drill files with the settings used for the zip files.
- `copper_groups.py` builds the copper of a KiCad board from the tracks, vias, pads and zone fills, and lists which pads are connected by copper. It also reports shorts between nets. Usage is `python3 tools/copper_groups.py <board.kicad_pcb> <reference>`. It prints the pads that each pad of the given footprint reaches.
- `make_ffc_footprints.py` makes the footprints in [lib](lib/) from the dimensions of the manufacturer drawings.

Expected differences reported by `verify_fab.py`:

- The 8.6 mm square hole of the sensor footprint (U2) is not drilled. It is inside the sensor cutout.
- The two locating holes of the USB-C connector (J3) are non-plated. See "Conversion from Altium to KiCad".
- 9 vias are missing. They belonged to the LED circuit, or were in the way of the connector for a second sensor.
- 8 vias for the connector for a second sensor are added.
- The holes of the USB-C connector and two vias next to it are different, because the connector was changed.

Usage:

```
python3 tools/verify_fab.py <adept-trackball>/hardware/electronics/PCBs/Madromys/Madromys.PcbDoc <folder with the unzipped Gerber files>
```

## Starting the bootloader

You do not need this for the first firmware upload.
A new board has an empty flash memory, so the RP2040 starts in the bootloader (BOOTSEL mode) automatically.

To update the firmware later, hold the bottom left button (matrix [0,0]) while you plug in the USB cable.

If the firmware is broken and the button does not work, use the two holes of MCU.J.1 on the left of the RP2040.
Connect the two holes with metal tweezers, and plug in the USB cable at the same time.
One hole is GND. The other hole is connected to the chip select line of the flash memory through a 1k resistor.

## License

The files in this folder are licensed under the CERN Open Hardware Licence Version 2, Strongly Reciprocal (CERN-OHL-S-2.0).
See [LICENSE](LICENSE).
This is different from the rest of this repository, which uses GPL-3.0.
The folder [sensor2-breakout](sensor2-breakout/) is an exception. It is CC0 1.0, the same as its original by jfedor2. See [sensor2-breakout/LICENSE](sensor2-breakout/LICENSE).

- Original design: Ploopy Madromys R1.001 (Ploopy Adept) by Ploopy Corporation, licensed under CERN-OHL-S-2.0.
  Source: https://github.com/ploopyco/adept-trackball
- Modifications: Copyright (C) 2026 Kotaro WAJIKI. Modified on 2026-10-11, 2026-12-30 and 2026-12-31. The changes are listed in "Changes from the original" and "Connector for a second sensor" above.
- Source Location of this modified design: https://github.com/beatenavenue/hw_gotoku55-trackball/tree/main/pcb

This design is provided "as is", without any warranty. See section 6 of the license.
