# Adafruit TB6612 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Dual bridge controls

AIN1/2, BIN1/2 and PWMA/B are motor controls. STBY pulls to VCC. PWRIN reaches VMOTOR via Q1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AIN1 | U1.21 (AIN1) |
| 9 | AIN2 | U1.22 (AIN2) |
| 6 | BIN1 | U1.17 (BIN1) |
| 5 | BIN2 | U1.16 (BIN2) |
| 3 | GND | C2.2, C3.2, J1.2, JP3.3, JP3.4, Q1.1 (G), U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2) |
| 10 | PWMA | U1.23 (PWMA) |
| 4 | PWMB | U1.15 (PWMB) |
| 1 | PWRIN | J1.1, Q1.3 (D) |
| 7 | STBY | R1.1, U1.19 (STBY) |
| 2 | VCC | C2.1, R1.2, U1.20 (VCC) |

## JP3 · Dual motor outputs

Pins 1–6 are MA1, MA2, GND, GND, MB2 and MB1. Each motor line reaches two U1 pads.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C2.2, C3.2, J1.2, JP1.3, Q1.1 (G), U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2) |
| 4 | GND | C2.2, C3.2, J1.2, JP1.3, Q1.1 (G), U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2) |
| 1 | MA1 | U1.1 (AOUT1), U1.2 (AOUT1) |
| 2 | MA2 | U1.5 (AOUT2), U1.6 (AOUT2) |
| 6 | MB1 | U1.11 (BOUT1), U1.12 (BOUT1) |
| 5 | MB2 | U1.7 (BOUT2), U1.8 (BOUT2) |
