# ADXL345 Eval Board v11 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. · Binary Eagle. Recheck the original schematic and board terminal groups.

## JP3 · Power rails

Exposes GND, RAW

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BAT2.GND@1 (-), C1.C (-), C3.2, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.C (-), IC1.18 (GND18) and 23 more in the pin evidence |
| 1 | RAW | BAT1.PWR@1 (+), S3.2 (P) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes GND, RX-I, TX-O, VCC · connects to IC1 FT232RLSSOP / U1 ATMEGA168

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BAT2.GND@1 (-), C1.C (-), C3.2, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.C (-), IC1.18 (GND18) and 23 more in the pin evidence |
| 3 | RX-I | IC1.1 (TXD), U1.30 (PD0(RXD)) |
| 4 | TX-O | IC1.5 (RXD), U1.31 (PD1(TXD)) |
| 1 | VCC | C1.A (+), C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C11.A (+), JP1.1, R3.2, S3.1 (O) and 8 more in the pin evidence |

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, PB0, PB1, PC4, PC5, PC6, PC7 and more · connects to U1 ATMEGA168

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BAT2.GND@1 (-), C1.C (-), C3.2, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.C (-), IC1.18 (GND18) and 23 more in the pin evidence |
| 3 | PB0 | U1.12 (PB0(ICP)) |
| 4 | PB1 | U1.13 (PB1(OC1A)) |
| 5 | PC4 | U1.27 (PC4(ADC4/SDA)) |
| 6 | PC5 | U1.28 (PC5(ADC5/SCL)) |
| 7 | PC6 | U1.19 (ADC6) |
| 8 | PC7 | U1.22 (ADC7) |
| 1 | VCC | C1.A (+), C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C11.A (+), JP2.1, R3.2, S3.1 (O) and 8 more in the pin evidence |
