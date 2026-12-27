# Simon Says PTH · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## JP4 · AVR inputs

A0 to A5 reach IC1 PC0 to PC5. No wired I²C peers.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.2, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), JP3.2, R1.P$2 (2), S1.3 (S) |
| 3 | A0 | IC1.23 (PC0(ADC0)) |
| 4 | A1 | IC1.24 (PC1(ADC1)) |
| 5 | A2 | IC1.25 (PC2(ADC2)) |
| 6 | A3 | IC1.26 (PC3(ADC3)) |
| 7 | A4 | IC1.27 (PC4(ADC4/SDA)) |
| 8 | A5 | IC1.28 (PC5(ADC5/SCL)) |
| 1 | GND | BAT1.GND@1 (-), C1.1, IC1.22 (AGND), IC1.8 (GND), JP1.5, JP1.6, JP2.1, JP3.6, JP5.2, JP6.2, JP7.1, JP8.2 and 11 more in the pin evidence |

## JP1 · AVR serial

RX-I and TX-O reach IC1. DTR couples to RESET via C2.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.1 |
| 5 | GND | BAT1.GND@1 (-), C1.1, IC1.22 (AGND), IC1.8 (GND), JP2.1, JP3.6, JP4.1, JP5.2, JP6.2, JP7.1, JP8.2, JP9.1 and 10 more in the pin evidence |
| 6 | GND | BAT1.GND@1 (-), C1.1, IC1.22 (AGND), IC1.8 (GND), JP2.1, JP3.6, JP4.1, JP5.2, JP6.2, JP7.1, JP8.2, JP9.1 and 10 more in the pin evidence |
| 3 | RX-I | IC1.2 (PD0(RXD)) |
| 2 | TX-O | IC1.3 (PD1(TXD)) |
| 4 | unconnected-(JP1-Pad4) | — |
