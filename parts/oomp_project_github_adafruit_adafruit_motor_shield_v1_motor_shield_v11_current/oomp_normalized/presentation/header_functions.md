# Motor Shield v1.1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## JP3 · Host breakout

Single host contact shared with J1.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-Pad3) | J1.3 |

## SER1 · Servo signal

PWM1A or PWM1B runs beside VCC and ground.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 32 more in the pin evidence |
| 1 | PWM1B | J3.3 |
| 2 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 8 more in the pin evidence |

## SERVO_2 · Servo signal

PWM1A or PWM1B runs beside VCC and ground.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 32 more in the pin evidence |
| 1 | PWM1A | J3.2 |
| 2 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 8 more in the pin evidence |

## JP4 · Power and control

Host rails include 9V, ground and VCC.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 9V | JP1.6, PWR0.1 |
| 2 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 31 more in the pin evidence |
| 3 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 31 more in the pin evidence |
| 1 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP8.1 and 8 more in the pin evidence |

## JP1 · Power and control

Host rails include 9V, ground and VCC.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 9V | JP4.4, PWR0.1 |
| 4 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 31 more in the pin evidence |
| 5 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 31 more in the pin evidence |
| 1 | RESET | RESET0.3 (P), RESET0.4 (P1) |
| 3 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP4.1, JP8.1 and 8 more in the pin evidence |
| 2 | unconnected-(JP1-Pad2) | — |

## JP2 · Host breakout

Six host breakout lines. No analog function established by the labels.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP2-Pad1) | JP5.1 |
| 2 | Net-(JP2-Pad2) | JP5.2 |
| 3 | Net-(JP2-Pad3) | JP5.3 |
| 4 | Net-(JP2-Pad4) | JP5.4 |
| 5 | Net-(JP2-Pad5) | JP5.5 |
| 6 | Net-(JP2-Pad6) | JP5.6 |

## JP10 · Ground access

Shared contacts on GND.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 2 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 3 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 4 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 5 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 6 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |

## JP5 · Host breakout

Six host breakout lines. No analog function established by the labels.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP2-Pad1) | JP2.1 |
| 2 | Net-(JP2-Pad2) | JP2.2 |
| 3 | Net-(JP2-Pad3) | JP2.3 |
| 4 | Net-(JP2-Pad4) | JP2.4 |
| 5 | Net-(JP2-Pad5) | JP2.5 |
| 6 | Net-(JP2-Pad6) | JP2.6 |

## JP8 · Power rails

Shared contacts on VCC.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 3 more in the pin evidence |
| 2 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 3 more in the pin evidence |
| 3 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 3 more in the pin evidence |
| 4 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 3 more in the pin evidence |
| 5 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 3 more in the pin evidence |
| 6 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP1.3, JP4.1 and 3 more in the pin evidence |

## J1 · Motor control

Host rows distribute direction register signals and PWM enables.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | DIR_CLK | IC3.11 (SCK) |
| 8 | DIR_EN | IC3.13 (G), R2.2 |
| 3 | Net-(J1-Pad3) | JP3.1 |
| 7 | PWM0A | IC2.9 (3-4EN) |
| 6 | PWM0B | IC2.1 (1-2EN) |
| 4 | PWM2B | IC1.9 (3-4EN) |
| 1 | unconnected-(J1-Pad1) | — |
| 2 | unconnected-(J1-Pad2) | — |

## J3 · Motor control

Host rows distribute direction register signals and PWM enables.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | DIR_LATCH | IC3.12 (RCK) |
| 1 | DIR_SER | IC3.14 (SER) |
| 7 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, C10.2, C11.2, C12.2, C13.2 and 32 more in the pin evidence |
| 2 | PWM1A | SERVO_2.1 |
| 3 | PWM1B | SER1.1 |
| 4 | PWM2A | IC1.1 (1-2EN) |
| 6 | unconnected-(J3-Pad6) | — |
| 8 | unconnected-(J3-Pad8) | — |
