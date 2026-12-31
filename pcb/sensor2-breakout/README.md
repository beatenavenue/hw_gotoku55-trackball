English | [日本語](README_ja.md)

# PMW3360 breakout with an FFC connector

This is a modified version of [jfedor2/pmw3360-breakout](https://github.com/jfedor2/pmw3360-breakout) (commit `13738ee`).
It is the board for the second sensor of the dual-sensor GOTOKU-55.
It connects to the connector S2.J.1 of the GOTOKU PCB with a flat cable (FFC).

This board is not built and not tested yet.

## Change

The 7-pin header J1 was replaced with an FFC connector. Nothing else was moved.

| Item | Value |
|---|---|
| Designator | J1 |
| Part | HDGC 1.0K-N-8PB (LCSC C2915554) |
| Type | FFC/FPC connector, 1.0 mm pitch, 8 pins, vertical, 4.5 mm high |
| Place | Same edge as the old header, on the component side. The cable leaves the board straight up from the component side, in the same direction as the old header. |

| Pin | Signal | Old header pin |
|---|---|---|
| 1 | GND | 1 |
| 2 | 3V3 | 2 |
| 3 | NCS | 3 |
| 4 | MISO | 4 |
| 5 | MOSI | 5 |
| 6 | SCLK | 6 |
| 7 | MOTION | 7 |
| 8 | GND | new |

- Pins 1 to 7 have the same order as the old header.
- The connector fits between the board edge and C1, so C1, R2, U2 and the other parts stay where they were.
- The traces from the old header pins were rerouted to the new pads.
- Pin 8 and the two fitting nails of the connector are connected to GND. One via to the ground pour on the bottom side was added next to the right fitting nail.
- The pin labels on both silkscreens were removed, because they no longer match the pins. A pin 1 mark is next to pin 1.
- The board label "v2" was changed to "v2 FFC".
- The footprint was made from the manufacturer drawing. See `../tools/make_ffc_footprints.py` and [../lib](../lib/).

## Files

- `PMW3360-ffc.kicad_pcb` is the board data for KiCad 7.
- `PMW3360-ffc-gerber.zip` is the Gerber and drill data.
- `PMW3360-ffc-BOM-JLC.csv` and `PMW3360-ffc-CPL-JLC.csv` are the BOM and the placement file for JLCPCB assembly.
- `PMW3360-ffc-preview.png` shows both sides. `PMW3360-ffc-j1-before-after.png` shows the area of J1 before and after the change.

## Ordering

Order it in the same way as the original board. It has 2 layers and is 1.6 mm thick.
The sensor PMW3360 has no LCSC number in the BOM, so it is not assembled. Solder it by hand.
Check the position and the direction of J1 in the placement preview. In the CPL file, the position is the center of the pads and the rotation is the rotation of our footprint.

## Checks

- Drill and outline. Compared with the Gerber files of jfedor2, the outline is the same. The 7 holes of the old header are removed, and 1 via is added.
- Connections. Each pin of the new connector reaches the same pads as the same pin of the old header. Pin 8 reaches the GND pads. There are no shorts. This was checked with `../tools/copper_groups.py`.
- DRC (KiCad 7). These findings are new.
  - The pads of the outer row are 0.38 mm from the board edge. The rule of this board is 0.5 mm. The 3V3 trace along the top edge was already 0.385 mm from the edge in the original board.
  - The courtyard of J1 overlaps the courtyards of C1 and of the upper right mounting hole. The pads of J1 and C1 are 0.28 mm apart. The body of J1 does not reach the screw head.
- The ground pour on the bottom side was filled again with KiCad 7. Away from the connector, its edges differ from the original Gerber files by less than 0.1 mm. The mounting holes got a local clearance of 0.508 mm, so that the pour keeps the same distance from them as in the original.

## Notes for the sensor housing

- The connector body is 15.15 mm wide and 2.0 mm deep. It is 4.5 mm high, and the lock goes up about 1.3 mm more when it is open.
- The old housing had space for a plug up to 9.8 mm above the board. The connector and the bend of the cable should fit into this space, but this was not checked.

## License

CC0 1.0, the same as the original board. See [LICENSE](LICENSE).
The original design is by jfedor2. The modification is by Kotaro WAJIKI, 2026-12-30.
