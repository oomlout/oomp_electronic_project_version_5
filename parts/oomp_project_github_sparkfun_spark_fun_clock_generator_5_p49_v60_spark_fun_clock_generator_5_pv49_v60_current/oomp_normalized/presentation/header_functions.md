# Spark Fun Clock Generator 5 PV49 V60 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SD/OE, SEL0/SCL, SEL1/SDA · connects to U1 IDT_5P49V60_CLOCK_GENERATOR / J1 QWIIC_RIGHT_ANGLE

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, FB1.1, FB1.2, J1.2 and 13 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 14 more in the pin evidence |
| 5 | SD/OE | U1.P7 (SD/OE) |
| 4 | SEL0/SCL | J1.4, J2.4, R1.2, U1.P9 (SEL0/SCL) |
| 3 | SEL1/SDA | J1.3, J2.3, R2.2, U1.P8 (SEL1/SDA) |

## J7 · Complementary clock input

CLKINB is the companion to CLKIN at J8.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$1 | CLKINB | U1.P2 (CLKINB) |

## J8 · Clock input

CLKIN is the companion to CLKINB at J7.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$1 | CLKIN | U1.P1 (CLKIN) |

## J3 · Clock output pairs

Access OUT1 through OUT4 and their corresponding B outputs.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | OUT1 | U1.P20 (OUT1) |
| 7 | OUT1B | U1.P19 (OUT1B) |
| 6 | OUT2 | U1.P17 (OUT2) |
| 5 | OUT2B | U1.P16 (OUT2B) |
| 4 | OUT3 | U1.P14 (OUT3) |
| 3 | OUT3B | U1.P13 (OUT3B) |
| 1 | OUT4 | U1.P11 (OUT4) |
| 2 | OUT4B | U1.P12 (OUT4B) |

## J5 · Ground access

Connect the common return · Exposes GND

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, D1.C and 7 more in the pin evidence |
