# Adafruit Motor Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · Analog fanout

AD0 to AD3 parallel the Arduino host.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | AD0 | U$1.A0 |
| 3 | AD1 | U$1.A1 |
| 2 | AD2 | U$1.A2 |
| 1 | AD3 | U$1.A3 |

## JP3 · Digital and bus

AD4/SDA and AD5/SCL share JP4 and U2. D8 to D13 and AREF parallel the host.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AD4/SDA | JP4.2, R7.1, U$1.A4 (A4/SDA), U$1.SDA, U2.27 (SDA) |
| 1 | AD5/SCL | JP4.1, R8.1, U$1.A5 (A5/SCL), U$1.SCL, U2.26 (SCL) |
| 3 | AREF | U$1.AREF |
| 10 | D8 | U$1.D8 |
| 9 | D9 | SERVO2.3, U$1.D9 |
| 8 | D10 | SERVO1.3, U$1.D10 |
| 7 | D11 | U$1.D11 |
| 6 | D12 | U$1.D12 |
| 5 | D13 | U$1.D13 |
| 4 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 30 more in the pin evidence |

## JP4 · I2C pair

AD4/SDA to U$1. AD5/SCL to U$1.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AD4/SDA | JP3.2, R7.1, U$1.A4 (A4/SDA), U$1.SDA, U2.27 (SDA) |
| 1 | AD5/SCL | JP3.1, R8.1, U$1.A5 (A5/SCL), U$1.SCL, U2.26 (SCL) |

## JP1 · Spare PWM

PWM0, PWM1, PWM14 and PWM15 reach U2.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWM0 | U2.6 (PWM0) |
| 2 | PWM1 | U2.7 (PWM1) |
| 3 | PWM14 | U2.21 (PWM14) |
| 4 | PWM15 | U2.22 (PWM15) |

## SERVO1 · Servo connection

+5V to U$1. D10 to U$1. GND to IC1.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C9.+, JP2.4, SERPWR0.1, SERVO2.2, SJ1.1, U$1.5V, U$1.5V_ICSP (5V) |
| 3 | D10 | JP3.8, U$1.D10 |
| 1 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 30 more in the pin evidence |

## SERVO2 · Servo connection

+5V to U$1. D9 to U$1. GND to IC1.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C9.+, JP2.4, SERPWR0.1, SERVO1.2, SJ1.1, U$1.5V, U$1.5V_ICSP (5V) |
| 3 | D9 | JP3.9, U$1.D9 |
| 1 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 30 more in the pin evidence |

## JP2 · Host supplies

VIN, +5V, +3V3, IOREF, reset and ground. Pad 8 pairs with RESERVED.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +3V3 | SJ1.3, U$1.3V |
| 4 | +5V | C9.+, SERPWR0.1, SERVO1.2, SERVO2.2, SJ1.1, U$1.5V, U$1.5V_ICSP (5V) |
| 6 | /RST | SW1.B (S), SW1.B' (S1), U$1.RESET (/RESET), U$1.RESET_ICSP (RST) |
| 2 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 29 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 29 more in the pin evidence |
| 7 | IOREF | U$1.IOREF |
| 1 | VIN | PWR0.2, U$1.VIN |
| 8 | N$2 | U$1.RESERVED |

## U$1 · Arduino host

AD4/SDA and AD5/SCL reach U2. ICSP exposes MISO, MOSI and SCK. D9 and D10 go to servo rows.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | +3V3 | JP2.5, SJ1.3 |
| 5V | +5V | C9.+, JP2.4, SERPWR0.1, SERVO1.2, SERVO2.2, SJ1.1 |
| 5V_ICSP | +5V | C9.+, JP2.4, SERPWR0.1, SERVO1.2, SERVO2.2, SJ1.1 |
| RESET | /RST | JP2.6, SW1.B (S), SW1.B' (S1) |
| RESET_ICSP | /RST | JP2.6, SW1.B (S), SW1.B' (S1) |
| A0 | AD0 | CN1.4 |
| A1 | AD1 | CN1.3 |
| A2 | AD2 | CN1.2 |
| A3 | AD3 | CN1.1 |
| A4 | AD4/SDA | JP3.2, JP4.2, R7.1, U2.27 (SDA) |
| SDA | AD4/SDA | JP3.2, JP4.2, R7.1, U2.27 (SDA) |
| A5 | AD5/SCL | JP3.1, JP4.1, R8.1, U2.26 (SCL) |
| SCL | AD5/SCL | JP3.1, JP4.1, R8.1, U2.26 (SCL) |
| AREF | AREF | JP3.3 |
| D0 | D0 | D0-7.1 |
| D1 | D1 | D0-7.2 |
| D2 | D2 | D0-7.3 |
| D3 | D3 | D0-7.4 |
| D4 | D4 | D0-7.5 |
| D5 | D5 | D0-7.6 |
| D6 | D6 | D0-7.7 |
| D7 | D7 | D0-7.8 |
| D8 | D8 | JP3.10 |
| D9 | D9 | JP3.9, SERVO2.3 |
| D10 | D10 | JP3.8, SERVO1.3 |
| D11 | D11 | JP3.7 |
| D12 | D12 | JP3.6 |
| D13 | D13 | JP3.5 |
| GND | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 27 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 27 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 27 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C9.-, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1') and 27 more in the pin evidence |
| IOREF | IOREF | JP2.7 |
| MISO | MISO | — |
| MOSI | MOSI | — |
| SCK | SCK | — |
| VIN | VIN | JP2.1, PWR0.2 |
| RESERVED | N$2 | JP2.8 |

## PWR0 · Motor supply link

Check jumper state before linking +12V and VIN.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +12V | C4.+, C5.+, IC1.13 (VM2), IC1.14 (VM3), IC1.24 (VM1), IC3.13 (VM2), IC3.14 (VM3), IC3.24 (VM1), LED1.A, Q1.3 (S) |
| 2 | VIN | JP2.1, U$1.VIN |

## D0-7 · Digital fanout

D0 through D7 parallel the Arduino host.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | U$1.D0 |
| 2 | D1 | U$1.D1 |
| 3 | D2 | U$1.D2 |
| 4 | D3 | U$1.D3 |
| 5 | D4 | U$1.D4 |
| 6 | D5 | U$1.D5 |
| 7 | D6 | U$1.D6 |
| 8 | D7 | U$1.D7 |
