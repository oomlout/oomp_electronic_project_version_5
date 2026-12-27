# SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · I²C access

SCL/SDA reach U1, both Qwiic sockets and address options.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3.3V | C1.1, C2.1, J1.2 (Pin_2), J2.2 (Pin_2), JP1.1 (A), JP3.2 (C), JP5.2 (B), JP9.2 (B), R1.1, R4.1, R5.1, U1.13 (DVDD) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J4.1 (Pin_1), J4.2 (Pin_2), J4.3 (Pin_3), J4.5 (Pin_5), J4.6 (Pin_6) and 4 more in the pin evidence |
| 4 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), JP7.2 (B), JP11.2 (B), R2.2, U1.16 (SCL) |
| 3 | SDA | J1.3 (Pin_3), J2.3 (Pin_3), JP6.2 (B), JP10.2 (B), R3.2, U1.15 (SDA) |

## J5 · Control contacts

DRDY and RESET reach U1 with separate pull-ups.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ~{DRDY} | R4.2, U1.14 (~{DRDY}) |
| 1 | ~{RESET} | R5.2, U1.3 (~{RESET}) |

## J3 · ADC and reference

AIN0–3 and REFP/N reach U1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | AIN0 | U1.11 (AIN0) |
| 5 | AIN1 | U1.10 (AIN1) |
| 2 | AIN2 | U1.7 (AIN2) |
| 1 | AIN3 | U1.6 (AIN3) |
| 3 | REFN | U1.8 (REFN) |
| 4 | REFP | U1.9 (REFP) |

## J4 · Analog supply

VDDA and ground reach the analog bypass branch. Check JP1.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J6.1 (Pin_1), JP4.2 (B), JP8.2 (B), U1.4 (DGND), U1.5 (AGND) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J6.1 (Pin_1), JP4.2 (B), JP8.2 (B), U1.4 (DGND), U1.5 (AGND) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J6.1 (Pin_1), JP4.2 (B), JP8.2 (B), U1.4 (DGND), U1.5 (AGND) |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J6.1 (Pin_1), JP4.2 (B), JP8.2 (B), U1.4 (DGND), U1.5 (AGND) |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J6.1 (Pin_1), JP4.2 (B), JP8.2 (B), U1.4 (DGND), U1.5 (AGND) |
| 4 | VDDA | C3.1, C4.1, JP1.2 (B), U1.12 (AVDD) |
