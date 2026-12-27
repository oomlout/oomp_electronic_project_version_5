# Adafruit TCA9548 A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 2SCL, 2SDA, 3SCL, 3SDA, 4SCL, 4SDA, 5SCL and more · connects to U1  TCA9548APWR

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2SCL | U1.9 (SCL2) |
| 1 | 2SDA | U1.8 (SDA2) |
| 4 | 3SCL | U1.11 (SCL3) |
| 3 | 3SDA | U1.10 (SDA3) |
| 6 | 4SCL | U1.14 (SCL4) |
| 5 | 4SDA | U1.13 (SDA4) |
| 8 | 5SCL | U1.16 (SCL5) |
| 7 | 5SDA | U1.15 (SDA5) |
| 10 | 6SCL | U1.18 (SCL6) |
| 9 | 6SDA | U1.17 (SDA6) |
| 12 | 7SCL | U1.20 (SCL7) |
| 11 | 7SDA | U1.19 (SDA7) |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 0SCL, 0SDA, 1SCL, 1SDA, A0, A1, A2 and more · connects to U1  TCA9548APWR / SCLPU0 SOLDERJUMPERCLOSED

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 0SCL | U1.5 (SCL0) |
| 9 | 0SDA | U1.4 (SDA0) |
| 12 | 1SCL | U1.7 (SCL1) |
| 11 | 1SDA | U1.6 (SDA1) |
| 6 | A0 | A0.1, R5.1, U1.1 (A0) |
| 7 | A1 | A1.1, R4.1, U1.2 (A1) |
| 8 | A2 | A2.2, R3.1, U1.21 (A2) |
| 2 | GND | C1.2, R3.2, R4.2, R5.2, U1.12 (GND) |
| 4 | INPUTSCL | SCLPU0.1, U1.22 (SCL) |
| 3 | INPUTSDA | SDAPU0.1, U1.23 (SDA) |
| 5 | RESET | R6.1, U1.3 (#RESET) |
| 1 | VCC | A0.2, A1.2, A2.1, C1.1, R1.2, R2.2, R6.2, U1.24 (VCC) |
