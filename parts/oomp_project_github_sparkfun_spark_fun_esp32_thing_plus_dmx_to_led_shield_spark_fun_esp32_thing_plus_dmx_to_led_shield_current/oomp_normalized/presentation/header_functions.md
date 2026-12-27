# Spark Fun ESP32 Thing Plus DMX to LED Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Pixel data and supply

DATA3 reaches U2 A3 alongside 5 V. SCL, SDA, GPIO, VBAT and EN have no peers.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C1.1, J6.P2 (2), J6.P4 (2), J8.P2 (2), J8.P4 (2), J10.P2 (2), J10.P4 (2), J12.2, U2.14 (VCCB), U6.1 (VIN+) |
| 4 | 13 | — |
| 10 | 14 | — |
| 8 | 15 | — |
| 5 | 20 | — |
| 9 | 32 | — |
| 7 | 33 | — |
| 6 | DATA3 | U2.4 (A3) |
| 2 | EN | — |
| 11 | SCL | — |
| 12 | SDA | — |
| 1 | VBAT | — |

## J1 · DMX logic

485/RX, 485/TX and enable reach the optocouplers. DATA1/2 and LED-CLOCK reach U2.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | R9.2, U2.1 (VCCA), U2.8 (OE), U3.8 (VCC), U4.2 (A), U5.2 (A) |
| 16 | 485/EN | R7.1 |
| 15 | 485/RX | R8.1 |
| 14 | 485/TX | R9.1, U3.6 (VOUT) |
| 5 | A0 | — |
| 6 | A1 | — |
| 7 | A2 | — |
| 8 | A3 | — |
| 9 | A4 | — |
| 10 | A5 | — |
| 12 | DATA1 | U2.2 (A1) |
| 13 | DATA2 | U2.3 (A2) |
| 4 | GND | C1.2, J5.P1 (1), J5.P3 (1), J9.P1 (1), J9.P3 (1), J11.P1 (1), J11.P3 (1), J12.1, U2.7 (GND), U3.5 (GND), U6.2 (VIN-) |
| 11 | LED-CLOCK | U2.5 (A4) |
| 3 | NC | — |
| 1 | RST | — |
