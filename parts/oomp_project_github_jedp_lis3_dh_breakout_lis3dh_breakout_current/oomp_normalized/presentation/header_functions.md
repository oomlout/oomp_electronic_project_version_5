# Jed Parsons LIS3DH · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes CS/MODE, INT1, INT2, SCL/SPC, SDA/SDI/SDO, SDO/SA0 · connects to LIS3DH LIS3DH / R1 100k

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/dual_six_pin`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | CS/MODE | R1.2, LIS3DH.8 (CS) |
| 1 | INT1 | LIS3DH.11 (INT1) |
| 2 | INT2 | LIS3DH.9 (INT2) |
| 5 | SCL/SPC | R2.2, LIS3DH.4 (SCL/SPC) |
| 4 | SDA/SDI/SDO | R3.2, LIS3DH.6 (SDA/SDI/SDO) |
| 3 | SDO/SA0 | I2C_ADDR.1 (A), LIS3DH.7 (SDO/SA0) |

## J2 · Analog signals

Measure or supply an analog signal · Exposes +3V3, ADC1, ADC2, ADC3, GND, VDD_IO · connects to LIS3DH LIS3DH / C3 0.1µ

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/dual_six_pin`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C1.1, C2.1, D1.2 (A), I2C_EN.2 (C), VDD_IO_3V3.2 (B), R1.1, R4.1, LIS3DH.14 (VDD) |
| 5 | ADC1 | LIS3DH.16 (ADC1) |
| 4 | ADC2 | LIS3DH.15 (ADC2) |
| 3 | ADC3 | LIS3DH.13 (ADC3) |
| 2 | GND | C1.2, C2.2, C3.2, R5.1, LIS3DH.10 (GND), LIS3DH.12 (GND), LIS3DH.5 (GND) |
| 6 | VDD_IO | C3.1, VDD_IO_3V3.1 (A), LIS3DH.1 (VDD_IO) |
