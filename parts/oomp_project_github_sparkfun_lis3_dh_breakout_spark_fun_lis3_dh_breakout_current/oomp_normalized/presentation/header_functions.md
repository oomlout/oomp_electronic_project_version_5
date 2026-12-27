# Spark Fun LIS3 DH Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SA0, SCL, SDA, VCC, ~{CS} · connects to U1 LIS3DH / R1 4.7k

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, J2.1, SJ1.1, U1.10 (RES), U1.12 (GND), U1.5 (GND) |
| 5 | SA0 | R3.1, SJ1.2, U1.7 (SA0/SDO) |
| 4 | SCL | R1.1, U1.4 (SCL/SPC) |
| 3 | SDA | R2.1, U1.6 (SDA/SDI) |
| 2 | VCC | C1.1, C2.1, R3.2, R4.2, SJ2.2, U1.1 (VDDIO), U1.14 (VDD) |
| 6 | ~{CS} | R4.1, U1.8 (~{CS}/MODE) |

## J2 · Analog signals

Measure or supply an analog signal · Exposes ADC1, ADC2, ADC3, GND, INT1, INT2 · connects to U1 LIS3DH

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ADC1 | U1.16 (ADC1) |
| 3 | ADC2 | U1.15 (ADC2) |
| 4 | ADC3 | U1.13 (ADC3) |
| 1 | GND | C1.2, C2.2, J1.1, SJ1.1, U1.10 (RES), U1.12 (GND), U1.5 (GND) |
| 5 | INT1 | U1.11 (INT1) |
| 6 | INT2 | U1.9 (INT2) |
