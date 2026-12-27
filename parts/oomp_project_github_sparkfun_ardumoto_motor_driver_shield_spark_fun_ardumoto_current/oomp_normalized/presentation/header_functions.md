# Spark Fun Ardumoto · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino motor shield

D2/8, D3/9, D4/7 and D10/11 feed direction and PWM selectors. A0-5 pass to J3. VCCIO selection uses JP11. SDA/SCL are open.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | J4.5, JP11.1 |
| 5V | 5V | J4.4, JP11.3 |
| RX | D0 | J1.1 |
| TX | D1 | J1.2 |
| D2 | D2 | J1.3, JP1.3 |
| D3 | D3 | J1.4, JP2.3 |
| D4 | D4 | J1.5, JP3.3 |
| D5 | D5 | J1.6 |
| D6 | D6 | J1.7 |
| D7 | D7 | J1.8, JP3.1 |
| D8 | D8 | J5.1, JP1.1 |
| D9 | D9 | J5.2, JP2.1 |
| D10 | D10 | J5.3, JP4.1 |
| D11 | D11 | J5.4, JP4.3 |
| D12 | D12 | J5.5 |
| D13 | D13 | J5.6 |
| GND@0 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-) and 13 more in the pin evidence |
| GND@1 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-) and 13 more in the pin evidence |
| GND@2 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-) and 13 more in the pin evidence |
| IOREF | IOREF | J4.7 |
| A0 | Net-(J3-Pad1) | J3.1 |
| A1 | Net-(J3-Pad2) | J3.2 |
| A2 | Net-(J3-Pad3) | J3.3 |
| A3 | Net-(J3-Pad4) | J3.4 |
| A4 | Net-(J3-Pad5) | J3.5 |
| A5 | Net-(J3-Pad6) | J3.6 |
| AREF | Net-(J15-Pad2) | J15.2 |
| RES | RESET | J4.6 |
| VIN | VIN | D1.C, D3.C, D5.C, D7.C, U2.6 (VS), C3.+, J4.1, J9.2, J10.2 |
| SCL | unconnected-(U1-PadSCL) | — |
| SDA | unconnected-(U1-PadSDA) | — |

## J11 · PWMA access

Single pad shared with U2 PWMA. Check JP2 before applying external control.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWMA | U2.8 (ENA), JP2.2, R6.2 |

## J12 · PWMB access

Single pad shared with U2 PWMB. Check JP4 before applying external control.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWMB | U2.14 (ENB), JP4.2, R5.2 |

## J13 · IN4 access

Single pad shared with U2 IN4. Check JP7 before applying external control.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IN4 | JP7.1, U2.15 (IN4) |

## J14 · IN2 access

Single pad shared with U2 IN2. Check JP6 before applying external control.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IN2 | JP6.2, U2.9 (IN2) |

## J2 · IN1 access

Single pad shared with U2 IN1. Check JP5 before applying external control.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IN1 | JP5.2, U2.7 (IN1) |

## J6 · IN3 access

Single pad shared with U2 IN3. Check JP8 before applying external control.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IN3 | JP8.1, U2.13 (IN3) |

## J9 · Motor supply

VIN and ground shared with J10 and the host.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-) and 15 more in the pin evidence |
| 2 | VIN | D1.C, D3.C, D5.C, D7.C, U2.6 (VS), C3.+, J4.1, J10.2, U1.VIN |

## J15 · Reference pair

U1 AREF and ground for external reference access.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-) and 15 more in the pin evidence |
| 2 | Net-(J15-Pad2) | U1.AREF |

## JP10 · Current sense B

U2 SENB and ground. Source describes a cuttable short. Verify the copper state before measurement.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-), U6.3 (P$V-) and 15 more in the pin evidence |
| 2 | SENB | U2.19 (SENSE_B) |

## JP9 · Current sense A

U2 SENA and ground. Source describes a cuttable short. Verify the copper state before measurement.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | D2.A, D4.A, D6.A, D8.A, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-), U6.3 (P$V-) and 15 more in the pin evidence |
| 1 | SENA | U2.2 (SENSE_A) |

## J8 · Motor outputs

U2 OUT1-4 are also available at J7. Each has two clamp diodes.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | OUT1 | D1.A, D2.C, J7.4, R1.2, R2.2, U2.4 (OUT1) |
| 3 | OUT2 | D3.A, D4.C, J7.3, LED1.C, LED3.A, U2.5 (OUT2) |
| 2 | OUT3 | D5.A, D6.C, J7.2, LED2.C, LED4.A, U2.16 (OUT3) |
| 1 | OUT4 | D7.A, D8.C, J7.1, R3.2, R4.2, U2.17 (OUT4) |

## J3 · Analog row

U1 A0-5 extend to this row on six separate unnamed nets.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J3-Pad1) | U1.A0 |
| 2 | Net-(J3-Pad2) | U1.A1 |
| 3 | Net-(J3-Pad3) | U1.A2 |
| 4 | Net-(J3-Pad4) | U1.A3 |
| 5 | Net-(J3-Pad5) | U1.A4 |
| 6 | Net-(J3-Pad6) | U1.A5 |

## J5 · High digital row

U1 D8-13 including D8/9/10/11 options for JP1, JP2 and JP4.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D8 | JP1.1, U1.D8 |
| 2 | D9 | JP2.1, U1.D9 (*D9) |
| 3 | D10 | JP4.1, U1.D10 (*D10) |
| 4 | D11 | JP4.3, U1.D11 (*D11) |
| 5 | D12 | U1.D12 |
| 6 | D13 | U1.D13 |

## J4 · Power row

U1 VIN, 3.3V, 5V, IOREF, reset and returns shared with the shield supply networks.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | JP11.1, U1.3.3V |
| 4 | 5V | JP11.3, U1.5V |
| 2 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-) and 14 more in the pin evidence |
| 3 | GND | D2.A, D4.A, D6.A, D8.A, JP9.2, JP10.1, U2.1 (GND), U2.10 (GND), U2.11 (GND), U2.20 (GND), U2.PAD (GND), U5.3 (P$V-) and 14 more in the pin evidence |
| 7 | IOREF | U1.IOREF |
| 6 | RESET | U1.RES |
| 1 | VIN | D1.C, D3.C, D5.C, D7.C, U2.6 (VS), C3.+, J9.2, J10.2, U1.VIN |

## J1 · Low digital row

U1 D0-7 with D2/3/4/7 options for direction and PWM on JP1-3.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | U1.RX |
| 2 | D1 | U1.TX |
| 3 | D2 | JP1.3, U1.D2 |
| 4 | D3 | JP2.3, U1.D3 (*D3) |
| 5 | D4 | JP3.3, U1.D4 |
| 6 | D5 | U1.D5 (*D5) |
| 7 | D6 | U1.D6 (*D6) |
| 8 | D7 | JP3.1, U1.D7 |
