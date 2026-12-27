# Touch Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino touch controller

SCL_H and SDA_H accompany the interrupt line. RX, TX and IOREF have no peers.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| D2 | *IRQ | IC1.1 (~{IRQ}) |
| 3.3V | 3.3V | C2.1, IC1.20 (VDD), Q1.1 (G), Q2.1 (G), R3.2, R5.2, R6.2 |
| 5V | 5V | R2.2, R4.2 |
| A0 | A0 | — |
| A1 | A1 | — |
| A2 | A2 | — |
| A3 | A3 | — |
| AREF | AREF | — |
| D3 | D3 | — |
| D4 | D4 | — |
| D5 | D5 | — |
| D6 | D6 | — |
| D7 | D7 | — |
| D8 | D8 | — |
| D9 | D9 | — |
| D10 | D10 | — |
| D11 | D11 | — |
| D12 | D12 | — |
| D13 | D13 | — |
| GND@0 | GND | C1.2, C2.2, IC1.6 (VSS), R1.1, SJ1.1 |
| GND@1 | GND | C1.2, C2.2, IC1.6 (VSS), R1.1, SJ1.1 |
| GND@2 | GND | C1.2, C2.2, IC1.6 (VSS), R1.1, SJ1.1 |
| IOREF | IOREF | — |
| RES | RESET | — |
| RX | RX | — |
| A5 | SCL_H | Q2.3 (D), R4.1 |
| SCL | SCL_H | Q2.3 (D), R4.1 |
| A4 | SDA_H | Q1.3 (D), R2.1 |
| SDA | SDA_H | Q1.3 (D), R2.1 |
| TX | TX | — |
| VIN | VIN | — |

## JP5 · Touch electrodes

ELE9 through ELE11 reach IC1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ELE9 | IC1.17 (ELE9/LED5) |
| 2 | ELE10 | IC1.18 (ELE10/LED6) |
| 1 | ELE11 | IC1.19 (ELE11/LED7) |
