# SparkFun Portability Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Shield storage

SHLD_PICO, SHLD_POCI, SHLD_SCK and select reach J1. Keep VBATT and 5V separate.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C5.1, C9.1, JP1.2 (B), R13.1, U1.1 (VIN), U3.4 (VIN), U7.2 (VOUT), U7.7 (VOUT) |
| 1 | GND | C1.2, C2.2, C6.2, C7.2, C8.2, C12.2, C13.2, C15.2, J1.10 (SHIELD), J1.6 (VSS), JP2.1 (A), R6.2 and 39 more in the pin evidence |
| 7 | SHLD_PICO | J1.3 (CMD/SDI) |
| 8 | SHLD_POCI | J1.7 (DAT0/SDO) |
| 9 | SHLD_SCK | J1.5 (CLK/SCK) |
| 6 | SHLD_~{CS} | J1.2 (DAT3/~{CS}), R5.2 |
| 3 | VBATT | C3.1, C4.1, JP5.2 (B), R17.1, U2.2 (CELL), U2.3 (VDD), U3.3 (V_{BAT}), U7.3 (VIN1) |
| 4 | unconnected-(J4-Pad4) | — |
| 5 | unconnected-(J4-Pad5) | — |

## J2 · Shield controls

SDA and SCL join U4. GPIO interrupt and 3V3_EN accompany the grounded contacts.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V3_EN | R13.2, U1.3 (EN) |
| 10 | GND | C1.2, C2.2, C6.2, C7.2, C8.2, C12.2, C13.2, C15.2, J1.10 (SHIELD), J1.6 (VSS), JP2.1 (A), R6.2 and 39 more in the pin evidence |
| 6 | GPIO_~{INT} | U4.13 (~{INT}) |
| 7 | SCL | R15.2, U4.14 (SCL), U5.18 (D0/SCK/SCL), U2.7 (SCL) |
| 8 | SDA | R16.2, U4.15 (SDA), U5.19 (D1/MOSI/SDA), U5.20 (D2/SDA), U2.8 (SDA) |
| 1 | unconnected-(J2-Pin_1-Pad1) | — |
| 3 | unconnected-(J2-Pin_3-Pad3) | — |
| 4 | unconnected-(J2-Pin_4-Pad4) | — |
| 5 | unconnected-(J2-Pin_5-Pad5) | — |
| 9 | unconnected-(J2-Pin_9-Pad9) | — |
