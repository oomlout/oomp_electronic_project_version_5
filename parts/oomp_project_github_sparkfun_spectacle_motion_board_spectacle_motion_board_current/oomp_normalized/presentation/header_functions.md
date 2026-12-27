# Spectacle Motion Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · PWM outputs

SERVO_0 through SERVO_4 each have 5V and ground.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | D5.C, J3.VBUS, J6.2, J7.2, J8.2, J9.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 18 more in the pin evidence |
| 3 | SERVO_0 | U1.9 (P3.0) |

## J6 · PWM outputs

SERVO_0 through SERVO_4 each have 5V and ground.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | D5.C, J3.VBUS, J5.2, J7.2, J8.2, J9.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 18 more in the pin evidence |
| 3 | SERVO_1 | U1.7 (P2.6) |

## J7 · PWM outputs

SERVO_0 through SERVO_4 each have 5V and ground.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | D5.C, J3.VBUS, J5.2, J6.2, J8.2, J9.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 18 more in the pin evidence |
| 3 | SERVO_2 | U1.29 (P1.0) |

## J8 · PWM outputs

SERVO_0 through SERVO_4 each have 5V and ground.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | D5.C, J3.VBUS, J5.2, J6.2, J7.2, J9.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 18 more in the pin evidence |
| 3 | SERVO_3 | U1.31 (P1.2) |

## J9 · PWM outputs

SERVO_0 through SERVO_4 each have 5V and ground.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | D5.C, J3.VBUS, J5.2, J6.2, J7.2, J8.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 18 more in the pin evidence |
| 3 | SERVO_4 | U1.2 (P2.0) |

## J2 · SWD debug

SWD_CLK and SWD_DATA reach U1 with XRES and supply contacts.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, JP1.2, R1.2, R2.1, R5.2, U1.27 (VDD), U2.5 (OUT) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 18 more in the pin evidence |
| 4 | SWD_CLK | U1.12 (P3.3) |
| 5 | SWD_DATA | U1.11 (P3.2) |
| 3 | XRES | R1.1, SW1.1, U1.24 (XRES) |

## J11 · Serial access

RXI and TXO accompany ground.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 17 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.2, C10.2, D1.3, D2.C, D3.C, D4.3 and 17 more in the pin evidence |
| 3 | RXI | U1.21 (P0.4) |
| 2 | TXO | U1.22 (P0.5) |
| 1 | unconnected-(J11-Pad1) | — |
| 4 | unconnected-(J11-Pad4) | — |
