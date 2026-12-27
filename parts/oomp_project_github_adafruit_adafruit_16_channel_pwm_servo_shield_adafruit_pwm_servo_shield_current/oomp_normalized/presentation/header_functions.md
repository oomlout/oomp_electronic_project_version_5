# Adafruit PWM Servo Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$44 · Arduino servo interface

SCL and SDA control the PWM path alongside ground and signal breakout contacts.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| GND | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| GND@1 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| GND@2 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| GND@3 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| VIN | N$18 | JP3.1 |
| 5V | N$23 | JP3.4, SJ1.1 |
| 3V | N$22 | JP3.5, SJ1.3 |
| IOREF | N$24 | JP3.7 |
| D7 | N$26 | JP4.1 |
| D6 | N$27 | JP4.2 |
| D5 | N$28 | JP4.3 |
| D4 | N$29 | JP4.4 |
| D3 | N$30 | JP4.5 |
| D2 | N$31 | JP4.6 |
| D1 | N$32 | JP4.7 |
| D0 | N$33 | JP4.8 |
| AREF | N$36 | JP7.3 |
| D13 | N$38 | JP7.5 |
| D12 | N$39 | JP7.6 |
| D11 | N$40 | JP7.7 |
| D10 | N$41 | JP7.8 |
| D9 | N$42 | JP7.9 |
| D8 | N$43 | JP7.10 |
| A3 | N$46 | JP8.3 |
| A2 | N$47 | JP8.4 |
| A1 | N$48 | JP8.5 |
| A0 | N$49 | JP8.6 |
| RESET | N$139 | JP3.6, SW1.B (S), SW1.B' (S1) |
| A5 | SCL | JP7.1, JP8.1, R3.1, U1.26 (SCL) |
| SCL | SCL | JP7.1, JP8.1, R3.1, U1.26 (SCL) |
| A4 | SDA | JP7.2, JP8.2, R4.1, U1.27 (SDA) |
| SDA | SDA | JP7.2, JP8.2, R4.1, U1.27 (SDA) |
| 5V_ICSP | unconnected-(U$44-5V-Pad5V_ICSP) | — |
| MISO | unconnected-(U$44-PadMISO) | — |
| MOSI | unconnected-(U$44-PadMOSI) | — |
| RESERVED | N$25 | JP3.8 |
| SCK | unconnected-(U$44-PadSCK) | — |
| RESET_ICSP | unconnected-(U$44-RST-PadRESET_ICSP) | — |

## JP7 · I²C access

SCL and SDA reach U1.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 27 more in the pin evidence |
| 3 | N$36 | U$44.AREF |
| 5 | N$38 | U$44.D13 |
| 6 | N$39 | U$44.D12 |
| 7 | N$40 | U$44.D11 |
| 8 | N$41 | U$44.D10 |
| 9 | N$42 | U$44.D9 |
| 10 | N$43 | U$44.D8 |
| 1 | SCL | JP8.1, R3.1, U$44.A5 (A5/SCL), U$44.SCL, U1.26 (SCL) |
| 2 | SDA | JP8.2, R4.1, U$44.A4 (A4/SDA), U$44.SDA, U1.27 (SDA) |

## JP1 · PWM outputs

PWM4–7 reach this row through individual series elements alongside 5.0V and ground.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 2 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 5 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 8 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 12 | GND | C1.2 (P$2), C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 3 | GND | C1.2 (P$2), C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 6 | GND | C1.2 (P$2), C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 9 | GND | C1.2 (P$2), C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 1 | N$3 | R11.8 (2) |
| 4 | N$2 | R11.7 (2) |
| 7 | N$4 | R11.6 (2) |
| 10 | N$5 | R11.5 (2) |

## JP2 · PWM outputs

PWM0–3 reach this row through individual series elements alongside 5.0V and ground.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 2 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 5 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 8 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 12 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 3 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 6 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 9 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.2, JP3.3, JP5.12, JP5.3, JP5.6 and 24 more in the pin evidence |
| 1 | N$6 | R13.8 (2) |
| 4 | N$7 | R13.7 (2) |
| 7 | N$8 | R13.6 (2) |
| 10 | N$9 | R13.5 (2) |

## JP5 · PWM outputs

PWM12–15 reach this row through individual series elements alongside 5.0V and ground.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 2 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 5 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 8 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 12 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 3 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 6 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 9 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 1 | N$17 | R12.8 (2) |
| 4 | N$16 | R12.7 (2) |
| 7 | N$15 | R12.6 (2) |
| 10 | N$14 | R12.5 (2) |

## JP6 · PWM outputs

PWM8–11 reach this row through individual series elements alongside 5.0V and ground.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 2 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 5 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 8 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 12 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 3 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 6 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 9 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.2 and 24 more in the pin evidence |
| 1 | N$13 | R14.8 (2) |
| 4 | N$12 | R14.7 (2) |
| 7 | N$11 | R14.6 (2) |
| 10 | N$10 | R14.5 (2) |

## JP8 · I²C and host row

SCL/SDA reach U1 alongside host breakout pins.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | N$46 | U$44.A3 |
| 4 | N$47 | U$44.A2 |
| 5 | N$48 | U$44.A1 |
| 6 | N$49 | U$44.A0 |
| 1 | SCL | JP7.1, R3.1, U$44.A5 (A5/SCL), U$44.SCL, U1.26 (SCL) |
| 2 | SDA | JP7.2, R4.1, U$44.A4 (A4/SDA), U$44.SDA, U1.27 (SDA) |

## JP3 · Power and control

Host power row includes reset and the SJ1 selection contacts.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP5.12 and 26 more in the pin evidence |
| 3 | GND | C1.2 (P$2), C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP5.12 and 26 more in the pin evidence |
| 1 | N$18 | U$44.VIN |
| 4 | N$23 | SJ1.1, U$44.5V |
| 5 | N$22 | SJ1.3, U$44.3V |
| 7 | N$24 | U$44.IOREF |
| 6 | N$139 | SW1.B (S), SW1.B' (S1), U$44.RESET (/RESET) |
| 8 | N$25 | U$44.RESERVED |

## JP4 · Digital I/O

Eight digital contacts connect to the Arduino host.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$26 | U$44.D7 |
| 2 | N$27 | U$44.D6 |
| 3 | N$28 | U$44.D5 |
| 4 | N$29 | U$44.D4 |
| 5 | N$30 | U$44.D3 |
| 6 | N$31 | U$44.D2 |
| 7 | N$32 | U$44.D1 |
| 8 | N$33 | U$44.D0 |
