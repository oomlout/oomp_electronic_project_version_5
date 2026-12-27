# pico hub75 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## +3V3 · Power rails

Exposes +3V3

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C5.1, C7.1, J5.6, J8.1, J8.2, J8.3, J9.1, R1.1, R2.1, U1.36 |
| 2 | +3V3 | C5.1, C7.1, J5.6, J8.1, J8.2, J8.3, J9.1, R1.1, R2.1, U1.36 |

## +5V · Power rails

Exposes +5V

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C6.1, C8.1, D1.1, J7.3, J7.2, J7.1, U1.39 |
| 1 | +5V | C6.1, C8.1, D1.1, J7.3, J7.2, J7.1, U1.39 |

## GND · Ground access

Connect the common return · Exposes GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, J1.4, J1.16, J10.1, J4.4, J5.3, J6.1, J6.2 and 13 more in the pin evidence |
| 2 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, J1.4, J1.16, J10.1, J4.4, J5.3, J6.1, J6.2 and 13 more in the pin evidence |

## J1 · HUB75 display bus

Two RGB groups share the connector with row selection, CLK, STB and OE. D and E depend on link settings.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J10.1, J4.4, J5.3, J6.1, J6.2 and 13 more in the pin evidence |
| 16 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J10.1, J4.4, J5.3, J6.1, J6.2 and 13 more in the pin evidence |
| 7 | /B1_LV | J2.6, U1.7 |
| 6 | /G1_LV | J2.5, U1.6 |
| 5 | /R1_LV | J2.4, U1.5 |
| 3 | /B0_LV | J2.3, U1.4 |
| 2 | /G0_LV | J2.2, U1.2 |
| 1 | /R0_LV | J2.1, U1.1 |
| 9 | /A_LV | J3.1, U1.9 |
| 10 | /B_LV | J3.2, U1.10 |
| 11 | /C_LV | J3.3, U1.11 |
| 13 | /CLK_LV | J4.1, U1.15 |
| 14 | /STB_LV | J4.2, U1.16 |
| 15 | /OE_LV | J4.3, U1.17 |
| 8 | Net-(J1-Pad8) | JP1.1 |
| 12 | Net-(J1-Pad12) | JP2.1 |

## J10 · Pico auxiliary contacts

Two unnamed lines reach U1 pins 41 and 43. The remaining contacts reach D1 pin 2 and GND.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J1.4, J1.16, J4.4, J5.3, J6.1 and 14 more in the pin evidence |
| 4 | Net-(D1-Pad2) | D1.2 |
| 3 | Net-(J10-Pad3) | U1.43 |
| 2 | Net-(J10-Pad2) | U1.41 |

## J2 · HUB75 RGB data

The R0, G0, B0 and R1, G1, B1 lines reach the two RGB groups at J1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | /B1_LV | J1.7, U1.7 |
| 5 | /G1_LV | J1.6, U1.6 |
| 4 | /R1_LV | J1.5, U1.5 |
| 3 | /B0_LV | J1.3, U1.4 |
| 2 | /G0_LV | J1.2, U1.2 |
| 1 | /R0_LV | J1.1, U1.1 |

## J3 · HUB75 row address

A through E select rows. D and E reach JP2 and JP1 respectively.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /A_LV | J1.9, U1.9 |
| 2 | /B_LV | J1.10, U1.10 |
| 3 | /C_LV | J1.11, U1.11 |
| 4 | /D_LV | JP2.2, U1.12 |
| 5 | /E_LV | JP1.2, U1.14 |

## J4 · HUB75 timing and enable

CLK_LV, STB_LV and OE_LV expose the display clock, strobe and output enable.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J1.4, J1.16, J10.1, J5.3, J6.1 and 14 more in the pin evidence |
| 1 | /CLK_LV | J1.13, U1.15 |
| 2 | /STB_LV | J1.14, U1.16 |
| 3 | /OE_LV | J1.15, U1.17 |

## J5 · Pico expansion pins

Four unnamed lines reach U1 pins 21, 22, 24 and 25 alongside +3V3 and GND.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J1.4, J1.16, J10.1, J4.4, J6.1 and 14 more in the pin evidence |
| 6 | +3V3 | +3V3.1, +3V3.2, C5.1, C7.1, J8.1, J8.2, J8.3, J9.1, R1.1, R2.1, U1.36 |
| 1 | Net-(J5-Pad1) | U1.21 |
| 2 | Net-(J5-Pad2) | U1.22 |
| 4 | Net-(J5-Pad4) | U1.24 |
| 5 | Net-(J5-Pad5) | U1.25 |

## J6 · Ground access

Connect the common return · Exposes GND

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J1.4, J1.16, J10.1, J4.4, J5.3 and 12 more in the pin evidence |
| 2 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J1.4, J1.16, J10.1, J4.4, J5.3 and 12 more in the pin evidence |
| 3 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J1.4, J1.16, J10.1, J4.4, J5.3 and 12 more in the pin evidence |

## J7 · Power rails

Exposes +5V

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +5V | +5V.2, +5V.1, C6.1, C8.1, D1.1, U1.39 |
| 2 | +5V | +5V.2, +5V.1, C6.1, C8.1, D1.1, U1.39 |
| 1 | +5V | +5V.2, +5V.1, C6.1, C8.1, D1.1, U1.39 |

## J8 · Power rails

Exposes +3V3

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | +3V3.1, +3V3.2, C5.1, C7.1, J5.6, J9.1, R1.1, R2.1, U1.36 |
| 2 | +3V3 | +3V3.1, +3V3.2, C5.1, C7.1, J5.6, J9.1, R1.1, R2.1, U1.36 |
| 3 | +3V3 | +3V3.1, +3V3.2, C5.1, C7.1, J5.6, J9.1, R1.1, R2.1, U1.36 |

## J9 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, /SDA, /SCL · connects to U1 Pico

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C5.2, C6.2, C7.2, C8.2, D2.1, GND.1, GND.2, J1.4, J1.16, J10.1, J4.4, J5.3 and 14 more in the pin evidence |
| 1 | +3V3 | +3V3.1, +3V3.2, C5.1, C7.1, J5.6, J8.1, J8.2, J8.3, R1.1, R2.1, U1.36 |
| 2 | /SDA | U1.19 |
| 3 | /SCL | U1.20 |

## JP1 · HUB75 row E link

The jumper contacts expose E_LV and J1 pin 8 separately. Check the link before use.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | /E_LV | J3.5, U1.14 |
| 1 | Net-(J1-Pad8) | J1.8 |

## JP2 · HUB75 row D link

The jumper contacts expose D_LV and J1 pin 12 separately. Check the link before use.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | /D_LV | J3.4, U1.12 |
| 1 | Net-(J1-Pad12) | J1.12 |
