# Qwiic Shield for Teensy Extended · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Alternate supply

Pin 2 feeds D1 anode. Pin 1 returns ground. Check D1_BP0 and the 3V isolation link.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | J1.AGND, J1.GND, J1.GND1, J1.GND2, J1.GND3, J1.GND4, J2.1, J3.1, J4.1, J5.1, S1.3 (2) |
| 2 | Net-(D1-PadA) | D1.A, D1_BP0.1 |

## J1 · Teensy host

SDA and SCL reach Qwiic. S1 takes PROG to ground. The host 3V feed uses an isolation link.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/teensy`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V@1 | 3.3V_1 | — |
| 3.3V@2 | 3.3V_2 | — |
| 5V | 5V | — |
| D+ | D+ | — |
| D- | D- | — |
| AGND | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| GND | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| GND1 | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| GND2 | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| GND3 | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| GND4 | GND | J2.1, J3.1, J4.1, J5.1, J6.1, S1.3 (2) |
| 3V | Net-(J1-Pad3V) | UNK3V3_ISO0.2 |
| PROG | Net-(J1-PadPROG) | S1.1 |
| 19 | SCL | J2.4, J3.4, J4.4, J5.4, R3.1 |
| 18 | SDA | J2.3, J3.3, J4.3, J5.3, R4.1 |
| VBAT | VBAT | — |
| VIN | VIN | — |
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
| 14 | unconnected-(J1-14/A0-Pad14) | — |
| 15 | unconnected-(J1-15/A1-Pad15) | — |
| 16 | unconnected-(J1-16/A2-Pad16) | — |
| 17 | unconnected-(J1-17/A3-Pad17) | — |
| 20 | unconnected-(J1-20/A6-Pad20) | — |
| 21 | unconnected-(J1-21/A7-Pad21) | — |
| 22 | unconnected-(J1-22/A8-Pad22) | — |
| 23 | unconnected-(J1-23/A9-Pad23) | — |
| 24 | unconnected-(J1-24/A10-Pad24) | — |
| 25 | unconnected-(J1-25/A11-Pad25) | — |
| 26 | unconnected-(J1-26/A12-Pad26) | — |
| 27 | unconnected-(J1-27/A13-Pad27) | — |
| 38 | unconnected-(J1-38/A14-Pad38) | — |
| 39 | unconnected-(J1-39/A15-Pad39) | — |
| 40 | unconnected-(J1-40/A16-Pad40) | — |
| 41 | unconnected-(J1-41/A17-Pad41) | — |
| 2 | unconnected-(J1-Pad2) | — |
| 28 | unconnected-(J1-Pad28) | — |
| 29 | unconnected-(J1-Pad29) | — |
| 30 | unconnected-(J1-Pad30) | — |
| 31 | unconnected-(J1-Pad31) | — |
| 32 | unconnected-(J1-Pad32) | — |
| 33 | unconnected-(J1-Pad33) | — |
| 34 | unconnected-(J1-Pad34) | — |
| 35 | unconnected-(J1-Pad35) | — |
| 36 | unconnected-(J1-Pad36) | — |
| 37 | unconnected-(J1-Pad37) | — |
| R | unconnected-(J1-PadR) | — |
