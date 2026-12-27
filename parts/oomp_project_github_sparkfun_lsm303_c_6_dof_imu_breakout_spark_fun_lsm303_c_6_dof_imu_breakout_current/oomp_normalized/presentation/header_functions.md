# Spark Fun LSM303 C 6 DOF IMU Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Review U2 LM3880 and sequencing pins.

## JP1 · I²C access + SPI access

Exposes GND, SCL/SCLK, SDA/SDI/SDO, VDD_IO · connects to U1 LSM303C / R2 4.7K

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.2, C4.1, U1.6 (GND), U1.8 (GND), U2.2 (GND) |
| 4 | SCL/SCLK | R2.1, U1.1 (SCL/SPC) |
| 3 | SDA/SDI/SDO | R5.1, U1.4 (SDA/SDI/SDO) |
| 2 | VDD_IO | C3.1, R3.1, R4.1, SJ1.2, SJ2.1, U1.10 (VDD_IO) |

## JP2 · Control and status

Use the control or status pins · Exposes DRDY_MAG, INT_MAG, INT_XL, VCC, ~{CS_MAG}, ~{CS_XL} · connects to U1 LSM303C

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DRDY_MAG | U1.11 (DRDY_MAG) |
| 6 | INT_MAG | U1.7 (INT_MAG) |
| 1 | INT_XL | U1.12 (INT_XL) |
| 4 | VCC | R1.1, SJ2.2, U2.1 (VCC), U2.3 (EN) |
| 5 | ~{CS_MAG} | R4.2, U1.3 (CS_MAG) |
| 3 | ~{CS_XL} | R3.2, U1.2 (CS_XL) |
