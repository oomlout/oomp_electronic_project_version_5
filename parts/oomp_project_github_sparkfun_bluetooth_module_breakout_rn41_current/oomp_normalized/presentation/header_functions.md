# RN41 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, PIO6, PIO7, PIO10, PIO11, RESET, SPICLK and more · connects to U1 BLUETOOTH-RN41"

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.C (-), U1.1 (GND), U1.12 (GND1), U1.28 (GND2), U1.29 (GND3) |
| 6 | PIO6 | U1.3 (PIO6) |
| 5 | PIO7 | U1.4 (PIO7) |
| 8 | PIO10 | U1.33 (PIO10) |
| 9 | PIO11 | U1.34 (PIO11) |
| 3 | RESET | U1.5 (RESET) |
| 4 | SPICLK | U1.6 (SPICLK) |
| 7 | SPIMOSI | U1.2 (SPIMOSI) |
| 1 | VCC | C1.1, C2.A (+), U1.11 (VDD) |
| 10 | unconnected-(JP1-Pad10) | — |

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes PIO2, PIO3, PIO4, PIO5, SPICSB, SPIMISO, UARTCTS and more · connects to U1 BLUETOOTH-RN41"

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | PIO2 | U1.19 (PIO2) |
| 5 | PIO3 | U1.20 (PIO3) |
| 3 | PIO4 | U1.22 (PIO4) |
| 4 | PIO5 | U1.21 (PIO5) |
| 2 | SPICSB | U1.23 (SPICSB) |
| 1 | SPIMISO | U1.24 (SPIMISO) |
| 7 | UARTCTS | U1.16 (UARTCTS) |
| 8 | UARTRTS | U1.15 (UARTRTS) |
| 10 | UARTRX | U1.13 (UARTRX) |
| 9 | UARTTX | U1.14 (UARTTX) |
