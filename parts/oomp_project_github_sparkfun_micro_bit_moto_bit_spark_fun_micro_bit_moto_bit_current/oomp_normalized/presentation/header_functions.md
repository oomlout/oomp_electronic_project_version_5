# Spark Fun Micro Bit Moto Bit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Bridge B outputs

BO1 and BO2 reach U4 bridge B.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BO1 | U4.4 (BOUT1) |
| 2 | BO2 | U4.5 (BOUT2) |

## J5 · Bridge A outputs

AO1 and AO2 reach U4 bridge A.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AO1 | U4.2 (AOUT1) |
| 2 | AO2 | U4.3 (AOUT2) |

## J6 · Host analog inputs

ANALOG_0 and ANALOG_1 reach U3 with 3.3V and GND contacts.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C9.1, J2.1 (VCC), J3.2, J7.3, J7.4, J8.3, J8.4, L1.P$2 (2), R1.2, R3.2, R4.2, R5.2 and 9 more in the pin evidence |
| 4 | 3.3V | C9.1, J2.1 (VCC), J3.2, J7.3, J7.4, J8.3, J8.4, L1.P$2 (2), R1.2, R3.2, R4.2, R5.2 and 9 more in the pin evidence |
| 1 | ANALOG_0 | U3.A36 (P0), U3.A37 (P0), U3.A38 (P0), U3.A39 (P0) |
| 2 | ANALOG_1 | U3.A28 (P1), U3.A29 (P1), U3.A30 (P1), U3.A31 (P1) |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |

## J7 · Host mixed I/O

ANALOG_2 and DIGITAL_8 reach U3 with 3.3V and GND contacts.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C9.1, J2.1 (VCC), J3.2, J6.3, J6.4, J8.3, J8.4, L1.P$2 (2), R1.2, R3.2, R4.2, R5.2 and 9 more in the pin evidence |
| 4 | 3.3V | C9.1, J2.1 (VCC), J3.2, J6.3, J6.4, J8.3, J8.4, L1.P$2 (2), R1.2, R3.2, R4.2, R5.2 and 9 more in the pin evidence |
| 1 | ANALOG_2 | U3.A19 (P2), U3.A20 (P2), U3.A21 (P2), U3.A22 (P2) |
| 2 | DIGITAL_8 | U3.A27 (P8) |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |

## J8 · Host digital I/O

DIGITAL_12 and DIGITAL_14 reach U3 with 3.3V and GND contacts.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C9.1, J2.1 (VCC), J3.2, J6.3, J6.4, J7.3, J7.4, L1.P$2 (2), R1.2, R3.2, R4.2, R5.2 and 9 more in the pin evidence |
| 4 | 3.3V | C9.1, J2.1 (VCC), J3.2, J6.3, J6.4, J7.3, J7.4, L1.P$2 (2), R1.2, R3.2, R4.2, R5.2 and 9 more in the pin evidence |
| 1 | DIGITAL_12 | U3.A23 (P12) |
| 2 | DIGITAL_14 | U3.A17 (P14) |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |

## J9 · Servo control

SERVO_15 and SERVO_16 reach U3 with VCC and GND contacts.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 31 more in the pin evidence |
| 1 | SERVO_15 | U3.A16 (P15) |
| 2 | SERVO_16 | U3.A15 (P16) |
| 3 | VCC | C3.1, C10.1, C11.1, J1.PWR, U2.2 (VIN), U2.3 (EN), U4.1 (VM) |
| 4 | VCC | C3.1, C10.1, C11.1, J1.PWR, U2.2 (VIN), U2.3 (EN), U4.1 (VM) |

## J3 · Host I²C

SDA and SCL reach both the micro:bit interface and U1 with 3.3V and GND.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C9.1, J2.1 (VCC), J6.3, J6.4, J7.3, J7.4, J8.3, J8.4, L1.P$2 (2), R1.2, R3.2, R4.2 and 10 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.C and 32 more in the pin evidence |
| 4 | SCL | U1.26 (P0.4), U3.A8 (P19) |
| 3 | SDA | U1.27 (P0.5), U3.A7 (P20) |
