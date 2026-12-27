# Adafruit Air Lift Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · ESP control row

ESP_BUSY, ESP_CS and ESP_RESET share the row with SCL/SDA.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | — |
| 9 | D6 | — |
| 8 | D9 | — |
| 2 | EN | R7.1, U2.3 (EN) |
| 6 | ESP_BUSY | X1.12 (IO33/A1_5/X32N) |
| 4 | ESP_CS | IC2.1 (~{OE}), R8.1, X1.29 (IO5) |
| 5 | ESP_RESET | X1.8 (EN) |
| 7 | Net-(JP3-Pad7) | SJ2.2 |
| 11 | SCL | CONN1.4 (SCL), ECC1.6 (SCL), R5.1 |
| 12 | SDA | CONN1.3 (SDA), ECC1.5 (SDA), R6.1 |
| 1 | VBAT | Q3.3 (D) |
| 3 | VBUS | D4.A, Q3.1 (G), R12.2 |

## JP1 · ESP data row

SCK, MOSI and gated MISO reach the radio. Check SJ3 and SJ4 for serial.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | A0 | — |
| 11 | A1 | — |
| 10 | A2 | — |
| 9 | A3 | — |
| 8 | A4 | — |
| 7 | A5 | — |
| 13 | GND | C1.2, C2.2, C6.2, C8.2, C10.2, C12.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), ECC1.4 (GND), IC2.3 (GND), R2.1 and 35 more in the pin evidence |
| 4 | MISO | IC2.4 (Y) |
| 5 | MOSI | X1.16 (IO14/A2_6) |
| 1 | NC | — |
| 2 | Net-(JP1-Pad2) | SJ3.2 |
| 3 | Net-(JP1-Pad3) | SJ4.2 |
| 15 | Net-(JP1-Pad15) | SJ1.1 |
| 16 | RESET | SW2.B (S), SW2.B' (S1) |
| 6 | SCK | X1.30 (IO18) |
| 14 | unconnected-(JP1-Pad14) | — |
