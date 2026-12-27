# Qwiic Shield for Arduino Nano · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Nano host

A4 and A5 carry HV_SDA and HV_SCL into the translated Qwiic bus. Check IOREF selection.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 17 | 3.3V | J1.2, J2.2, J3.2, J4.2, JP1.2, PWRREF0.3 |
| 27 | 5V | PWRREF0.1 |
| 29 | GND | J1.1, J2.1, J3.1, J4.1 |
| 4 | GND | J1.1, J2.1, J3.1, J4.1 |
| 24 | HV_SCL | Q2.3 (D), R3.1 |
| 23 | HV_SDA | Q1.3 (D), R1.1 |
| 28 | — | — |
| 3 | — | — |
| 19 | unconnected-(J5-A0-Pad19) | — |
| 20 | unconnected-(J5-A1-Pad20) | — |
| 21 | unconnected-(J5-A2-Pad21) | — |
| 22 | unconnected-(J5-A3-Pad22) | — |
| 25 | unconnected-(J5-A6-Pad25) | — |
| 26 | unconnected-(J5-A7-Pad26) | — |
| 18 | unconnected-(J5-AREF-Pad18) | — |
| 2 | unconnected-(J5-D0/RX-Pad2) | — |
| 1 | unconnected-(J5-D1/TX-Pad1) | — |
| 5 | unconnected-(J5-D2-Pad5) | — |
| 6 | unconnected-(J5-D3-Pad6) | — |
| 7 | unconnected-(J5-D4-Pad7) | — |
| 8 | unconnected-(J5-D5-Pad8) | — |
| 9 | unconnected-(J5-D6-Pad9) | — |
| 10 | unconnected-(J5-D7-Pad10) | — |
| 11 | unconnected-(J5-D8-Pad11) | — |
| 12 | unconnected-(J5-D9-Pad12) | — |
| 13 | unconnected-(J5-D10-Pad13) | — |
| 14 | unconnected-(J5-D11-Pad14) | — |
| 15 | unconnected-(J5-D12-Pad15) | — |
| 16 | unconnected-(J5-D13-Pad16) | — |
| 30 | unconnected-(J5-VIN-Pad30) | — |
