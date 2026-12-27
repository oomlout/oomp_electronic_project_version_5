# Adafruit MLX90393 Wide Range Magnetometer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Control and status

Use the control or status pins · Exposes GND, INT/TRIG_3V, MISO_3V, SENB · connects to U1 MLX90393

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, JP3.3, R2.1, R2.2 (1), U1.13 (VSS), U2.2 (GND) |
| 2 | INT/TRIG_3V | U1.7 (INT/TRIG) |
| 3 | MISO_3V | U1.6 (MISO) |
| 1 | SENB | D1.C |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, A0_3V, A1_3V, GND, INT_3V, SCL, SDA and more · connects to U1 MLX90393 / Q1 BSS138

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, D1.A, Q1.2 (G), Q1.5 (G), R1.6 (2), R1.8 (2), R2.6 (2), U1.15 (VDD), U1.8 (VDDIO), U2.5 (OUT) |
| 7 | A0_3V | R2.8 (2), U1.12 (A0) |
| 8 | A1_3V | R2.7 (2), U1.11 (A1) |
| 3 | GND | C1.2, C2.2, JP2.4, R2.1, R2.2 (1), U1.13 (VSS), U2.2 (GND) |
| 6 | INT_3V | U1.1 (INT) |
| 4 | SCL | Q1.6 (D), R1.2 (1) |
| 5 | SDA | Q1.3 (D), R1.4 (1) |
| 1 | VIN | C2.1, R1.5 (2), R1.7 (2), U2.1 (IN), U2.3 (EN) |
