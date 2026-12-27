# LIS3DH Qwiic 1x1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J3 Qwiic_RA / J5 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, J3.2 (Pin_2), J5.2 (Pin_2), JP1.2 (B), JP2.2 (B), R1.2, R4.2, U1.1 (VDDIO), U1.14 (VDD) |
| 1 | GND | C1.2, C2.2, D1.1 (K), J3.1 (Pin_1), J5.1 (Pin_1), JP3.1 (A), U1.10 (RES), U1.12 (GND), U1.5 (GND) |
| 4 | SCL | J3.4 (Pin_4), J5.4 (Pin_4), R3.1, U1.4 (SCL/SPC) |
| 3 | SDA | J3.3 (Pin_3), J5.3 (Pin_3), R2.1, U1.6 (SDA/SDI) |

## J1 · Chip select and address

The CS and shared SDO/address lines supplement the clock and data pins on a separate header.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ADDR/SDO | JP3.2 (B), R4.1, U1.7 (SA0/SDO) |
| 1 | ~{CS} | R1.1, U1.8 (~{CS}/MODE) |

## J2 · Analog signals

Measure or supply an analog signal · Exposes ADC1, ADC2, ADC3, INT1, INT2 · connects to U1 LIS3DH

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ADC1 | U1.16 (ADC1) |
| 4 | ADC2 | U1.15 (ADC2) |
| 3 | ADC3 | U1.13 (ADC3) |
| 2 | INT1 | U1.11 (INT1) |
| 1 | INT2 | U1.9 (INT2) |
