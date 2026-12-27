# Adafruit Power Boost Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino boosted supply

U4 feeds the 5 V path through F1 and D1. Check R2 for battery sensing on A0 to A5.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | D1.C |
| 3V | 3V | — |
| A0 | A0 | ANALOG0.6, SJ1.2 |
| A1 | A1 | ANALOG0.5, SJ2.2 |
| A2 | A2 | ANALOG0.4, SJ3.2 |
| A3 | A3 | ANALOG0.3, SJ4.2 |
| A4 | A4 | ANALOG0.2, SJ5.2 |
| A5 | A5 | ANALOG0.1, SJ6.2 |
| GND | GND | BATT_IN0.2 (1), C4.2, C6.2, C7.2, C8.2, C9.-, LED2.C, LED4.C, R4.2, R5.2, R10.1, R11.1 and 22 more in the pin evidence |
| GND1 | GND | BATT_IN0.2 (1), C4.2, C6.2, C7.2, C8.2, C9.-, LED2.C, LED4.C, R4.2, R5.2, R10.1, R11.1 and 22 more in the pin evidence |
| GND2 | GND | BATT_IN0.2 (1), C4.2, C6.2, C7.2, C8.2, C9.-, LED2.C, LED4.C, R4.2, R5.2, R10.1, R11.1 and 22 more in the pin evidence |
| RESET | RESET | SW1.2 (S), SW1.4 (S1) |
| VIN | VIN | — |
| AREF | unconnected-(U2-PadAREF) | — |
| D0 | unconnected-(U2-PadD0) | — |
| D1 | unconnected-(U2-PadD1) | — |
| D2 | unconnected-(U2-PadD2) | — |
| D3 | unconnected-(U2-PadD3) | — |
| D4 | unconnected-(U2-PadD4) | — |
| D5 | unconnected-(U2-PadD5) | — |
| D6 | unconnected-(U2-PadD6) | — |
| D7 | unconnected-(U2-PadD7) | — |
| D8 | unconnected-(U2-PadD8) | — |
| D9 | unconnected-(U2-PadD9) | — |
| D10 | unconnected-(U2-PadD10) | — |
| D11 | unconnected-(U2-PadD11) | — |
| D12 | unconnected-(U2-PadD12) | — |
| D13 | unconnected-(U2-PadD13) | — |
| IOREF | unconnected-(U2-PadIOREF) | — |
| RESERVED | unconnected-(U2-PadRESERVED) | — |
| SCL | unconnected-(U2-PadSCL) | — |
| SDA | unconnected-(U2-PadSDA) | — |

## ANALOG0 · Battery monitor

SJ1–6 can select an A0–5 contact via R2 to VBAT.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | SJ1.2, U2.A0 |
| 5 | A1 | SJ2.2, U2.A1 |
| 4 | A2 | SJ3.2, U2.A2 |
| 3 | A3 | SJ4.2, U2.A3 |
| 2 | A4 | SJ5.2, U2.A4 (A4/SDA) |
| 1 | A5 | SJ6.2, U2.A5 (A5/SCL) |
