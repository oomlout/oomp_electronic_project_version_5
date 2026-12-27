# Spark Fun open Scale · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · DVDD option

JP6 can select this 3.3V labelled contact or 5V for HX711 DVDD.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-Pad1) | JP6.1 |

## JP2 · B channel

B+ and B- reach U1 directly.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B+ | U1.10 (INB+) |
| 2 | B- | U1.9 (INB-) |

## J4 · Bridge corner

2 to J5. A+ to JP11. Net-(J2-Pad1) to J2.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2 | J5.2 |
| 3 | A+ | JP3.2, JP11.4, R4.1 |
| 1 | Net-(J2-Pad1) | J2.1 |

## J5 · Bridge corner

2 to J4. AVDD to C12. Net-(J3-Pad1) to J3.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2 | J4.2 |
| 3 | AVDD | C12.2, C16.1, JP3.5, JP11.1, L1.1 |
| 1 | Net-(J3-Pad1) | J3.1 |

## JP3 · A channel

A+ and A- reach U1 through R4 and R3. AVDD and GND accompany the pair.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A+ | J4.3, JP11.4, R4.1 |
| 3 | A- | J3.3, JP11.3, R3.1 |
| 5 | AVDD | C12.2, C16.1, J5.3, JP11.1, L1.1 |
| 1 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.C (-), C10.2, C11.1, C12.1, C13.2, C14.2 and 23 more in the pin evidence |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.C (-), C10.2, C11.1, C12.1, C13.2, C14.2 and 23 more in the pin evidence |

## JP1 · Temperature

TEMP_DAT reaches U4 and R14 pulls to 5V. Check the sensor protocol before connecting.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C4.1, C6.1, C7.1, C9.A (+), C13.1, F1.2, JP4.1, JP5.2, JP6.2, JP9.VCC (4), Q3.2 (E), R2.2 and 11 more in the pin evidence |
| 3 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.C (-), C10.2, C11.1, C12.1, C13.2, C14.2 and 24 more in the pin evidence |
| 2 | TEMP_DAT | JP4.2, R14.1, U4.2 (PD4(XCK/T0)) |

## J2 · Bridge corner

GND to U1. Net-(J2-Pad1) to J4. Net-(J2-Pad2) to J3.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.C (-), C10.2, C11.1, C12.1, C13.2, C14.2 and 24 more in the pin evidence |
| 1 | Net-(J2-Pad1) | J4.1 |
| 2 | Net-(J2-Pad2) | J3.2 |

## J3 · Bridge corner

A- to JP11. Net-(J2-Pad2) to J2. Net-(J3-Pad1) to J5.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A- | JP3.3, JP11.3, R3.1 |
| 2 | Net-(J2-Pad2) | J2.2 |
| 1 | Net-(J3-Pad1) | J5.1 |

## JP9 · FTDI serial

5V to U1. DTR to C1. GND to U1. RXD to U4. TXD to U4.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| VCC | 5V | C4.1, C6.1, C7.1, C9.A (+), C13.1, F1.2, JP1.1, JP4.1, JP5.2, JP6.2, Q3.2 (E), R2.2 and 11 more in the pin evidence |
| DTR | DTR | C1.1, Q4.3 (D), R18.1 |
| CTS | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.C (-), C10.2, C11.1, C12.1, C13.2, C14.2 and 23 more in the pin evidence |
| GND | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.C (-), C10.2, C11.1, C12.1, C13.2, C14.2 and 23 more in the pin evidence |
| TXO | RXD | R11.1, U4.30 (PD0(RXD)) |
| RXI | TXD | R12.1, U4.31 (PD1(TXD)) |

## JP5 · AVR programming

D11 to D13 share the AVR programming row with RST, 5V and GND.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C4.1, C6.1, C7.1, C9.A (+), C13.1, F1.2, JP1.1, JP4.1, JP6.2, JP9.VCC (4), Q3.2 (E), R2.2 and 11 more in the pin evidence |
| 4 | D11 | U4.15 (PB3(MOSI/OC2)) |
| 1 | D12 | U4.16 (PB4(MISO)) |
| 3 | D13 | R5.2, U4.17 (PB5(SCK)) |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.C (-), C10.2, C11.1, C12.1, C13.2, C14.2 and 24 more in the pin evidence |
| 5 | RST | C1.2, R2.1, S2.3 (2), U4.29 (PC6(/RESET)) |
