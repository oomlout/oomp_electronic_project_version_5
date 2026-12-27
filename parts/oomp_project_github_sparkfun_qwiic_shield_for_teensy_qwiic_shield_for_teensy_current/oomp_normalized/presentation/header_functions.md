# Qwiic Shield for Teensy · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Alternate supply

Pin 2 feeds D1 anode. Pin 1 returns ground. Check D1_BP0 and the 3V isolation link.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | J1.AGND, J1.GND, J1.GND1, J2.1, J3.1, J4.1, J5.1, S1.3 (2) |
| 2 | Net-(D1-PadA) | D1.A, D1_BP0.1 |

## J1 · Teensy host

SDA and SCL reach Qwiic. S1 takes PROG to ground. The host 3V feed uses an isolation link.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/teensy`

| Contact | Net | Other contacts on the net |
|---|---|---|
| AGND | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| GND | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| GND1 | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| 3.3V | NC | — |
| 3V | Net-(J1-Pad3V) | UNK3V3_ISO0.2 |
| PROG | Net-(J1-PadPROG) | S1.1 |
| 19 | SCL | J2.4, J3.4, J4.4, J5.4, R3.1 |
| 18 | SDA | J2.3, J3.3, J4.3, J5.3, R4.1 |
| VBAT | VBAT | — |
| VIN | VIN | — |
| VUSB | VUSB | — |
| 0 | unconnected-(J1-0/RX1-Pad0) | — |
| 1 | unconnected-(J1-1/TX1-Pad1) | — |
| 3 | unconnected-(J1-3*-Pad3) | — |
| 4 | unconnected-(J1-4*-Pad4) | — |
| 5 | unconnected-(J1-5*-Pad5) | — |
| 6 | unconnected-(J1-6*-Pad6) | — |
| 7 | unconnected-(J1-7/RX3-Pad7) | — |
| 8 | unconnected-(J1-8/TX3-Pad8) | — |
| 9 | unconnected-(J1-9*/RX2-Pad9) | — |
| 10 | unconnected-(J1-10*/TX2/CS-Pad10) | — |
| 11 | unconnected-(J1-11/DOUT-Pad11) | — |
| 12 | unconnected-(J1-12/DIN-Pad12) | — |
| 13 | unconnected-(J1-13/SCK-Pad13) | — |
| 14 | unconnected-(J1-A0/14-Pad14) | — |
| 15 | unconnected-(J1-A1/15-Pad15) | — |
| 16 | unconnected-(J1-A2/16-Pad16) | — |
| 17 | unconnected-(J1-A3/17-Pad17) | — |
| 20 | unconnected-(J1-A6/20*-Pad20) | — |
| 21 | unconnected-(J1-A7/21*-Pad21) | — |
| 22 | unconnected-(J1-A8/22*-Pad22) | — |
| 23 | unconnected-(J1-A9/23*-Pad23) | — |
| 2 | unconnected-(J1-Pad2) | — |
| A10 | unconnected-(J1-PadA10) | — |
| A11 | unconnected-(J1-PadA11) | — |
| A14/DAC | unconnected-(J1-PadA14/DAC) | — |
| AREF | unconnected-(J1-PadAREF) | — |
