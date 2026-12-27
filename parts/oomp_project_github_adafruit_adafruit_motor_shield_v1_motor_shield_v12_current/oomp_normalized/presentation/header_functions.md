# Motor Shield v1.2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## U$1 · Arduino motor controls

DIR_CLK, DIR_EN, DIR_LATCH and DIR_SER accompany six PWM lines. Verify D7 and D8.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| VIN | 9V | JP3.6, PWRJMP0.1 |
| D4 | DIR_CLK | IC3.11 (SCK), JP1.4 |
| D7 | DIR_EN | IC3.13 (G), JP1.1, R2.2 |
| D12 | DIR_LATCH | IC3.12 (RCK), JP2.4 |
| D8 | DIR_SER | IC3.14 (SER), JP2.8 |
| GND | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 24 more in the pin evidence |
| GND1 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 24 more in the pin evidence |
| GND2 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 24 more in the pin evidence |
| D2 | Net-(JP1-Pad6) | JP1.6 |
| D1 | Net-(JP1-Pad7) | JP1.7 |
| D0 | Net-(JP1-Pad8) | JP1.8 |
| AREF | Net-(JP2-Pad1) | JP2.1 |
| D13 | Net-(JP2-Pad3) | JP2.3 |
| 3V | Net-(JP3-Pad2) | JP3.2 |
| A0 | Net-(JP5-Pad1) | JP5.1 |
| A1 | Net-(JP5-Pad2) | JP5.2 |
| A2 | Net-(JP5-Pad3) | JP5.3 |
| A3 | Net-(JP5-Pad4) | JP5.4 |
| A4 | Net-(JP5-Pad5) | JP5.5 |
| A5 | Net-(JP5-Pad6) | JP5.6 |
| D6 | PWM0A | IC2.9 (3-4EN), JP1.2 |
| D5 | PWM0B | IC2.1 (1-2EN), JP1.3 |
| D9 | PWM1A | JP2.7, SERVO2.1 |
| D10 | PWM1B | JP2.6, SER1.1 |
| D11 | PWM2A | IC1.1 (1-2EN), JP2.5 |
| D3 | PWM2B | IC1.9 (3-4EN), JP1.5 |
| RESET | RESET | JP3.1, RESET0.3 (P), RESET0.4 (P1) |
| 5V | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 9 more in the pin evidence |

## JP10 · Ground access

Shared contacts on GND.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 21 more in the pin evidence |
| 2 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 21 more in the pin evidence |
| 3 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 21 more in the pin evidence |
| 4 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 21 more in the pin evidence |
| 5 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 21 more in the pin evidence |
| 6 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 21 more in the pin evidence |

## JP8 · Power rails

Shared contacts on VCC.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 4 more in the pin evidence |
| 2 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 4 more in the pin evidence |
| 3 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 4 more in the pin evidence |
| 4 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 4 more in the pin evidence |
| 5 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 4 more in the pin evidence |
| 6 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 4 more in the pin evidence |

## JP5 · Host breakout

Six host breakout lines. No analog function established by the labels.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP5-Pad1) | U$1.A0 |
| 2 | Net-(JP5-Pad2) | U$1.A1 |
| 3 | Net-(JP5-Pad3) | U$1.A2 |
| 4 | Net-(JP5-Pad4) | U$1.A3 |
| 5 | Net-(JP5-Pad5) | U$1.A4 |
| 6 | Net-(JP5-Pad6) | U$1.A5 |

## JP4 · Power rails

Shared contacts on GND, VCC.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 26 more in the pin evidence |
| 2 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP8.1 and 9 more in the pin evidence |

## SER1 · Servo signal

PWM1A or PWM1B runs beside VCC and ground.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 26 more in the pin evidence |
| 1 | PWM1B | JP2.6, U$1.D10 |
| 2 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 9 more in the pin evidence |

## SERVO2 · Servo signal

PWM1A or PWM1B runs beside VCC and ground.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 26 more in the pin evidence |
| 1 | PWM1A | JP2.7, U$1.D9 |
| 2 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP3.3, JP4.2 and 9 more in the pin evidence |

## JP3 · Power and control

Host supply row includes 9V, VCC and reset.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 9V | PWRJMP0.1, U$1.VIN |
| 4 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 25 more in the pin evidence |
| 5 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 25 more in the pin evidence |
| 2 | Net-(JP3-Pad2) | U$1.3V |
| 1 | RESET | RESET0.3 (P), RESET0.4 (P1), U$1.RESET (/RESET) |
| 3 | VCC | C1.+, C2.1, C3.+, C4.1, C5.+, C6.1, IC1.16 (VCC1), IC2.16 (VCC1), IC3.10 (SCL), IC3.16 (VCC), JP4.2, JP8.1 and 9 more in the pin evidence |

## JP1 · Motor control

Host rows distribute direction register signals and PWM enables.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | DIR_CLK | IC3.11 (SCK), U$1.D4 |
| 1 | DIR_EN | IC3.13 (G), R2.2, U$1.D7 |
| 6 | Net-(JP1-Pad6) | U$1.D2 |
| 7 | Net-(JP1-Pad7) | U$1.D1 |
| 8 | Net-(JP1-Pad8) | U$1.D0 |
| 2 | PWM0A | IC2.9 (3-4EN), U$1.D6 |
| 3 | PWM0B | IC2.1 (1-2EN), U$1.D5 |
| 5 | PWM2B | IC1.9 (3-4EN), U$1.D3 |

## JP2 · Motor control

Host rows distribute direction register signals and PWM enables.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | DIR_LATCH | IC3.12 (RCK), U$1.D12 |
| 8 | DIR_SER | IC3.14 (SER), U$1.D8 |
| 2 | GND | C1.-, C2.2, C3.-, C4.2, C5.-, C6.2, C7.-, C8.-, IC1.12 (GND4), IC1.13 (GND3), IC1.4 (GND1), IC1.5 (GND2) and 26 more in the pin evidence |
| 1 | Net-(JP2-Pad1) | U$1.AREF |
| 3 | Net-(JP2-Pad3) | U$1.D13 |
| 7 | PWM1A | SERVO2.1, U$1.D9 |
| 6 | PWM1B | SER1.1, U$1.D10 |
| 5 | PWM2A | IC1.1 (1-2EN), U$1.D11 |
