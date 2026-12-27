# Teensy View · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · OLED data and control options

Optional unpopulated header. Jumpers select CS on 12, SDIN on 9 or 13, D/C on 7 and reset on 4. Includes ground.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C5.2, C6.2, OLED1.6 (VSS), R1.1 |
| 4 | Net-(J1-Pad4) | JP4.1 |
| 7 | Net-(J1-Pad7) | JP5.3 |
| 9 | Net-(J1-Pad9) | JP2.1 |
| 12 | Net-(J1-Pad12) | JP1.3 |
| 13 | Net-(J1-Pad13) | JP2.3 |
| 2 | unconnected-(J1-Pad2) | — |
| 3 | unconnected-(J1-Pad3) | — |
| 5 | unconnected-(J1-Pad5) | — |
| 6 | unconnected-(J1-Pad6) | — |
| 8 | unconnected-(J1-Pad8) | — |
| 10 | unconnected-(J1-Pad10) | — |
| 11 | unconnected-(J1-Pad11) | — |
| 14 | unconnected-(J1-Pad14) | — |

## J2 · OLED clock and control options

Optional unpopulated header. Jumpers select CS on 8, SCLK on 1 or 2, D/C on 9 and reset on 3. Includes VCC.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J2-Pad1) | JP3.3 |
| 2 | Net-(J2-Pad2) | JP3.1 |
| 3 | Net-(J2-Pad3) | JP4.3 |
| 8 | Net-(J2-Pad8) | JP1.1 |
| 9 | Net-(J2-Pad9) | JP5.1 |
| 12 | VCC | C1.1, C2.1, OLED1.5 (VDDB), OLED1.7 (VDD), R4.2 |
| 4 | unconnected-(J2-Pad4) | — |
| 5 | unconnected-(J2-Pad5) | — |
| 6 | unconnected-(J2-Pad6) | — |
| 7 | unconnected-(J2-Pad7) | — |
| 10 | unconnected-(J2-Pad10) | — |
| 11 | unconnected-(J2-Pad11) | — |
| 13 | unconnected-(J2-Pad13) | — |
| 14 | unconnected-(J2-Pad14) | — |
